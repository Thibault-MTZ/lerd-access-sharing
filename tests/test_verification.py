import json
import os
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
import threading
import time
import unittest
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from access_probe import observe
from native_policy import PolicyError, native_policy


class Lab(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        lab = self.server
        parsed = urlsplit(self.path)
        if parsed.path == '/api/sites':
            data = lab.sites
        elif parsed.path == '/api/share-access':
            if lab.policy_status != 200:
                self.send_error(lab.policy_status)
                return
            if 'export' in parse_qs(parsed.query):
                data = {'version': 1, 'policies': lab.policies}
            else:
                site = parse_qs(parsed.query)['site'][0]
                branch = parse_qs(parsed.query, keep_blank_values=True)['branch'][0]
                data = next(p for p in lab.policies if p['site'] == site and p['branch'] == branch)
        else:
            lab.unexpected.append(self.path)
            self.send_error(404)
            return
        if self.headers.get('X-Lerd-Plugin-Token') != lab.token:
            self.send_error(403)
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_HEAD(self):
        lab = self.server
        lab.hits.append((self.path, dict(self.headers)))
        if lab.delay:
            time.sleep(lab.delay)
        self.send_response(lab.status)
        for name, value in lab.response_headers.items():
            self.send_header(name, value)
        self.end_headers()


class VerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab = ThreadingHTTPServer(('127.0.0.1', 0), Lab)
        cls.lab.token = 'test-only-loopback'
        cls.url = 'http://127.0.0.1:' + str(cls.lab.server_port)
        cls.thread = threading.Thread(target=cls.lab.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.lab.shutdown()
        cls.thread.join()
        cls.lab.server_close()

    def setUp(self):
        self.lab.hits = []
        self.lab.unexpected = []
        self.lab.delay = 0
        self.lab.policy_status = 200
        self.lab.status = 401
        self.lab.response_headers = {'WWW-Authenticate': 'Basic realm="fixture"'}
        self.target = {'site': 'demo', 'branch': 'feature'}
        self.branch = {'branch': 'feature', 'public_shared': True, 'public_share_url': self.url}
        self.lab.sites = [{'name': 'demo', 'worktrees': [self.branch]}]
        self.lab.policies = [dict(self.target, version=1, enforcement='native', mode='password',
                                  networks=[], users=[], revision=2,
                                  rate={'requests_per_second': 0, 'burst': 60})]

    def call(self, command, data=None, **env):
        environment = dict(os.environ, LERD_API_URL=self.url, LERD_API_TOKEN=self.lab.token,
                           LERD_METHOD='POST' if command == 'verify' else 'GET', LERD_QUERY='')
        environment.update(env)
        return subprocess.run([sys.executable, '-B', str(ROOT / 'bin' / command)],
                              input=json.dumps(data), env=environment, text=True,
                              encoding='utf-8', capture_output=True, timeout=10)

    def result(self, command, data=None):
        proc = self.call(command, data)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_diagnostic_export_and_actual_rule(self):
        snapshot = self.result('shares')
        self.assertEqual(snapshot['policy_state'], 'read')
        parent, branch = snapshot['shares']
        self.assertFalse(parent['access_policy_reported'])
        self.assertEqual(branch['access_summary']['mode'], 'password')
        for status, expected in [(404, 'absent'), (401, 'denied'), (403, 'denied'), (503, 'read_error')]:
            with self.subTest(status=status):
                self.lab.policy_status = status
                snapshot = self.result('shares')
                self.assertEqual(snapshot['policy_state'], expected)
                self.assertEqual(len(snapshot['shares']), 2)
                for row in snapshot['shares']:
                    self.assertFalse(row['access_policy_reported'])
                    self.assertNotIn('access_summary', row)

    def test_invalid_export_preserves_inventory(self):
        self.lab.policies = [{'unexpected': True}]
        self.assertEqual(self.result('shares')['policy_state'], 'read_error')

    def test_missing_api_names_required_core_capability(self):
        self.lab.policy_status = 404
        env = dict(LERD_API_URL=self.url, LERD_API_TOKEN=self.lab.token)
        with self.assertRaises(PolicyError) as caught:
            native_policy(None, environ=env)
        self.assertEqual(caught.exception.state, 'absent')
        self.assertIn('/api/share-access', str(caught.exception))
        self.assertIn('cœur LERD', str(caught.exception))
        snapshot = self.result('shares')
        self.assertFalse(snapshot['native_access_available'])
        self.assertEqual(snapshot['policy_state'], 'absent')
        self.assertEqual(len(snapshot['shares']), 2)

    def test_anonymous_basic_challenge(self):
        result = self.result('verify', self.target)
        self.assertEqual(result['http_status'], 401)
        self.assertIn('Basic observé', result['observation'])
        self.assertIn('401 Basic attendu', result['expected'])
        self.assertIsNotNone(datetime.fromisoformat(result['observed_at']).tzinfo)
        self.assertIn('Hôte LERD', result['source'])
        [(route, headers)] = self.lab.hits
        self.assertEqual(route, '/')
        self.assertFalse(set(map(str.lower, headers)) & {'authorization', 'cookie',
                         'proxy-authorization', 'x-lerd-plugin-token', 'forwarded', 'x-forwarded-for'})
        self.assertNotIn(self.lab.token, str(result))
        self.lab.response_headers = {}
        self.assertIn('non identifié', self.result('verify', self.target)['observation'])

    def test_redirect_stops_after_first_head(self):
        self.lab.status = 302
        self.lab.response_headers = {'Location': self.url + '/never', 'Set-Cookie': 'unused=test'}
        result = self.result('verify', self.target)
        self.assertEqual(result['http_status'], 302)
        self.assertIn('non suivie', result['observation'])
        self.assertEqual([route for route, _ in self.lab.hits], ['/'])
        self.assertEqual(self.lab.unexpected, [])

    def test_unreadable_policy_and_local_200(self):
        self.lab.policy_status = 503
        self.lab.status = 200
        result = self.result('verify', self.target)
        self.assertEqual(result['http_status'], 200)
        self.assertIn('Règle non lue', result['expected'])

    def test_timeout_has_no_invented_status(self):
        self.lab.delay = 0.15
        status, basic, error = observe(urlsplit(self.url), timeout=0.025)
        self.assertIsNone(status)
        self.assertFalse(basic)
        self.assertIn('Délai', error)

    def test_only_exact_published_target_can_trigger_request(self):
        for body in [dict(self.target, url=self.url), {'site': 'demo', 'branch': ''},
                     {'site': 'demo', 'branch': 'other'}]:
            self.assertNotEqual(self.call('verify', body).returncode, 0)
        self.assertNotEqual(self.call('verify', self.target, LERD_METHOD='GET').returncode, 0)
        self.assertNotEqual(self.call('verify', self.target, LERD_QUERY='url=ignored').returncode, 0)
        for candidate in [self.url + '/api/sites', self.url + '/?secret=x',
                          self.url.replace('http://', 'http://user:pass@')]:
            self.branch['public_share_url'] = candidate
            self.assertNotEqual(self.call('verify', self.target).returncode, 0)
        self.branch['public_share_url'] = self.url
        self.lab.sites[0]['paused'] = True
        self.assertNotEqual(self.call('verify', self.target).returncode, 0)
        self.lab.sites[0]['paused'] = False
        self.branch['public_shared'] = False
        self.assertNotEqual(self.call('verify', self.target).returncode, 0)
        self.assertEqual(self.lab.hits, [])
