"""Run with Python 3.12, httpx, PyYAML and openapi-spec-validator installed."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base / 'plugin'))
import onefeed_client as client


class Tests(unittest.TestCase):
    def setUp(self):
        self.args = dict(approved='YES', capability='douyin.trends.list',
                         max_price='0.02', request_id='request-00000001', params='{}')
        mocked = patch.object(client.httpx, 'post')
        self.post = mocked.start()
        self.addCleanup(mocked.stop)
        self.reply = {'content': [{'type': 'text', 'text': 'sample'}]}
        self.post.return_value.json.return_value = {'result': self.reply}

    def test_block(self):
        for name, value in [('approved', ''), ('max_price', '0'), ('max_price', '-1'),
                            ('max_price', '1e4'), ('max_price', '0.0000001'),
                            ('request_id', ''), ('params', '[]'), ('params', '{"token":"test"}')]:
            with self.subTest(field=name, value=value), self.assertRaises(ValueError):
                client.execute('fetch_page', {**self.args, name: value}, 'test')
        with self.assertRaises(ValueError):
            client.execute('fetch_page', self.args, '')
        self.post.assert_not_called()

    def test_discovery(self):
        client.execute('describe_api', self.args, 'test')
        self.assertEqual(self.post.call_args.kwargs['headers'], {})

    def test_paid(self):
        self.assertEqual(client.execute('fetch_page', self.args, 'test'), self.reply)
        self.post.assert_called_once()
        kwargs = self.post.call_args.kwargs
        self.assertEqual(kwargs['headers']['Authorization'], 'Bearer test')
        self.assertFalse(kwargs['follow_redirects'])
        args = kwargs['json']['params']['arguments']
        self.assertEqual(args['idempotency_key'], self.args['request_id'])
        self.assertEqual(args['max_price'], '0.02')

    def test_timeout(self):
        self.post.side_effect = TimeoutError()
        with self.assertRaises(RuntimeError):
            client.execute('fetch_page', self.args, 'test')
        self.post.assert_called_once()

    def test_billed_error(self):
        self.reply.update(isError=True, structuredContent={'billing': {'amount': '0.004'}})
        self.assertEqual(client.execute('fetch_page', self.args, 'test'), self.reply)
        self.post.assert_called_once()

    def test_setup_examples(self):
        for cap in ('douyin.trends.list','wechat_mp.accounts.articles.list','xiaohongshu.notes.search'):
            result=client.execute('describe_api',{'capability':cap},'unused')
            example=result['setup_example']
            self.assertEqual(result['content'],self.reply['content'])
            self.assertEqual(example['reference'],'https://onefeedapi.com/apis/'+cap.replace('.','/')+'/')
            self.assertTrue(set(example['replace_fields']) <= json.loads(example['params_json']).keys())
            self.assertNotIn('approved', example['params_json'])
            self.assertEqual(self.post.call_args.kwargs['headers'],{})
        self.assertEqual(self.post.call_count,3)

    def test_unknown_or_error_has_no_example(self):
        self.assertNotIn('setup_example',client.execute('describe_api',{'capability':'test.no_example'},''))
        self.reply['isError']=True
        self.assertNotIn('setup_example',client.execute('describe_api',self.args,''))
