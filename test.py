"""
Simple test file to verify all endpoints
Run with: python test.py
"""

import requests
import json
import os

BASE_URL = os.getenv('BASE_URL', 'http://localhost:3000')

# Test cases
tests = [
    {
        'name': 'Fibonacci - Valid',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'fibonacci': 7},
        'expected_status': 200
    },
    {
        'name': 'Fibonacci - Boundary (0)',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'fibonacci': 0},
        'expected_status': 200
    },
    {
        'name': 'Fibonacci - Invalid (negative)',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'fibonacci': -5},
        'expected_status': 400
    },
    {
        'name': 'Prime - Valid',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'prime': [2, 4, 7, 9, 11]},
        'expected_status': 200
    },
    {
        'name': 'Prime - Empty array',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'prime': []},
        'expected_status': 400
    },
    {
        'name': 'LCM - Valid',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'lcm': [12, 18, 24]},
        'expected_status': 200
    },
    {
        'name': 'LCM - Contains zero',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'lcm': [12, 0, 24]},
        'expected_status': 400
    },
    {
        'name': 'HCF - Valid',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'hcf': [24, 36, 60]},
        'expected_status': 200
    },
    {
        'name': 'AI - Valid',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'AI': "What is the capital of France?"},
        'expected_status': 200
    },
    {
        'name': 'AI - Empty string',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'AI': ""},
        'expected_status': 400
    },
    {
        'name': 'Multiple keys',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'fibonacci': 5, 'prime': [2, 3]},
        'expected_status': 400
    },
    {
        'name': 'Invalid key',
        'endpoint': '/bfhl',
        'method': 'POST',
        'body': {'invalid': "test"},
        'expected_status': 400
    },
    {
        'name': 'Health check',
        'endpoint': '/health',
        'method': 'GET',
        'expected_status': 200
    }
]


def run_test(test):
    """Run a single test"""
    try:
        url = f"{BASE_URL}{test['endpoint']}"
        
        if test['method'] == 'POST':
            response = requests.post(
                url,
                json=test.get('body'),
                headers={'Content-Type': 'application/json'}
            )
        else:
            response = requests.get(url)
        
        data = response.json()
        passed = response.status_code == test['expected_status']
        status = '✅ PASS' if passed else '❌ FAIL'
        
        print(f"{status} - {test['name']}")
        print(f"  Expected: {test['expected_status']}, Got: {response.status_code}")
        
        if not passed or os.getenv('VERBOSE'):
            print(f"  Response: {json.dumps(data, indent=2)}")
        
        print()
        return passed
    
    except Exception as e:
        print(f"❌ ERROR - {test['name']}")
        print(f"  Error: {e}")
        print()
        return False


def check_server():
    """Check if server is running"""
    try:
        requests.get(f"{BASE_URL}/health", timeout=5)
        return True
    except:
        print(f"❌ Server not reachable at {BASE_URL}")
        print("   Make sure the server is running: python app.py")
        return False


def run_all_tests():
    """Run all tests"""
    print('🧪 Running API Tests...\n')
    print(f'Base URL: {BASE_URL}\n')
    
    if not check_server():
        return
    
    passed = 0
    failed = 0
    
    for test in tests:
        if run_test(test):
            passed += 1
        else:
            failed += 1
    
    print('═' * 50)
    print(f'Total Tests: {len(tests)}')
    print(f'✅ Passed: {passed}')
    print(f'❌ Failed: {failed}')
    print('═' * 50)
    
    if failed == 0:
        print('\n🎉 All tests passed!')
    else:
        print(f'\n⚠️  {failed} test(s) failed')


if __name__ == '__main__':
    run_all_tests()
