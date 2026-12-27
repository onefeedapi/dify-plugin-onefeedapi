import json
import re
from decimal import Decimal
import httpx


def send(name, args, key=None):
    headers = {}
    if name != 'describe':
        if not key or not key.strip():
            raise ValueError('Missing credential')
        headers['Authorization'] = 'Bearer ' + key
    payload = {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
               'params': {'name': name, 'arguments': args}}
    try:
        response = httpx.post('https://onefeedapi.com/mcp', json=payload,
                              headers=headers, timeout=150, follow_redirects=False)
        response.raise_for_status()
        data = response.json()
        result = data.get('result')
        if data.get('error') or not isinstance(result, dict) or not result.get('content'):
            raise ValueError()
    except Exception:
        raise RuntimeError('No valid receipt. Check the usage ledger before retrying.') from None
    if result.get('isError') and name == 'account':
        raise ValueError('Account check failed')
    return result


def execute(tool, p, key):
    cap = p['capability']
    if not re.fullmatch(r'[a-z0-9_]+(?:\.[a-z0-9_]+)+', cap):
        raise ValueError('Invalid capability')
    if tool == 'describe_api':
        result = send('describe', {'capability': cap})
        if result.get('isError'):
            return result
        examples = {
            'douyin.trends.list': {'board': 'hot_search'},
            'xiaohongshu.notes.search': {'query': 'commuter backpack', 'sort': 'latest'},
            'wechat_mp.accounts.articles.list': {'id': 'PUBLIC_ACCOUNT_ID', 'tab': 'articles'},
        }
        if cap not in examples:
            return result
        return {**result, 'setup_example': {
            'params_json': json.dumps(examples[cap], separators=(',', ':')),
            'replace_fields': ['id'] if cap.startswith('wechat_mp.') else [],
            'reference': 'https://onefeedapi.com/apis/' + cap.replace('.', '/') + '/',
        }}
    if tool != 'fetch_page' or p.get('approved') != 'YES':
        raise ValueError('Explicit approval required')
    limit = p.get('max_price', '')
    if not re.fullmatch(r'[0-9]{1,7}(?:\.[0-9]{1,6})?', limit) or Decimal(limit) <= 0:
        raise ValueError('Positive USD limit required')
    rid = p.get('request_id', '')
    if not re.fullmatch('[A-Za-z0-9-]{16,64}', rid):
        raise ValueError('Request identifier required')
    params = json.loads(p['params'])
    if not isinstance(params, dict) or any(k.lower() in {
            'api_key', 'authorization', 'token', 'key', 'max_price', 'idempotency_key'} or not isinstance(v, (str, int, float)) for k, v in params.items()):
        raise ValueError('Expected public query parameters')
    return send('call', dict(capability=cap, params=params, max_price=limit,
                             idempotency_key=rid), key)
