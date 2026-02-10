import requests, json

BASE = 'http://localhost:3000'

try:
    r = requests.get(f'{BASE}/health', timeout=5)
    print('GET /health', r.status_code)
    try:
        print(json.dumps(r.json()))
    except Exception:
        print(r.text)
except Exception as e:
    print('GET /health ERROR', e)

try:
    payload = {'fibonacci': 5}
    r = requests.post(f'{BASE}/bfhl', json=payload, headers={'Content-Type': 'application/json'}, timeout=10)
    print('\nPOST /bfhl', r.status_code)
    try:
        print(json.dumps(r.json()))
    except Exception:
        print(r.text)
except Exception as e:
    print('POST /bfhl ERROR', e)
