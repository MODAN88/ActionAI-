#!/usr/bin/env python
"""
Python Execution Agent - Complete Integrated Test
Starts the server and runs tests in a comprehensive demo
"""
import multiprocessing
import time
import requests
import json
import sys

def run_server():
    """Run the Flask development server."""
    from app import create_app
    app = create_app()
    # Run server in single-threaded mode to avoid issues
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False,
        threaded=True
    )

def run_tests():
    """Run API tests against the server."""
    # Wait for server to start
    time.sleep(3)
    
    BASE_URL = 'http://127.0.0.1:5000'
    
    print("\n" + "="*70)
    print("  PYTHON EXECUTION AGENT - COMPREHENSIVE TEST SUITE")
    print("="*70 + "\n")
    
    tests = []
    
    # Test 1: Health Check
    print("Test 1: Health Check")
    try:
        r = requests.get(f'{BASE_URL}/api/health', timeout=5)
        data = r.json()
        success = r.status_code == 200 and 'status' in data
        print(f"  Status Code: {r.status_code}")
        print(f"  Response: {json.dumps(data, indent=2)}")
        print(f"  Result: {'[PASS]' if success else '[FAIL]'}\n")
        tests.append(('Health Check', success))
    except Exception as e:
        print(f"  [FAIL] - {str(e)[:60]}\n")
        tests.append(('Health Check', False))
    
    # Test 2: Simple Code Execution
    print("Test 2: Simple Code Execution")
    try:
        code = 'print("Hello World")\nresult = 5 + 3\nprint(f"5 + 3 = {result}")'
        r = requests.post(f'{BASE_URL}/api/execute', json={'code': code}, timeout=5)
        data = r.json()
        success = (r.status_code == 200 and data['success'] and 
                   'Hello World' in data['stdout'] and '8' in data['stdout'])
        print(f"  Status Code: {r.status_code}")
        print(f"  Success: {data['success']}")
        print(f"  Output:\n{data['stdout']}")
        print(f"  Result: {'PASS' if success else 'FAIL'}\n")
        tests.append(('Simple Code', success))
    except Exception as e:
        print(f"  FAIL - {str(e)[:60]}\n")
        tests.append(('Simple Code', False))
    
    # Test 3: Code with Error
    print("Test 3: Error Handling (Division by Zero)")
    try:
        code = 'x = 10\ny = 0\nz = x / y'
        r = requests.post(f'{BASE_URL}/api/execute', json={'code': code}, timeout=5)
        data = r.json()
        success = (r.status_code == 200 and not data['success'] and 
                   data['error_type'] is not None)
        print(f"  Status Code: {r.status_code}")
        print(f"  Success: {data['success']}")
        print(f"  Error Type: {data['error_type']}")
        print(f"  Stderr (truncated): {data['stderr'][:100]}...")
        print(f"  Result: {'PASS' if success else 'FAIL'}\n")
        tests.append(('Error Handling', success))
    except Exception as e:
        print(f"  FAIL - {str(e)[:60]}\n")
        tests.append(('Error Handling', False))
    
    # Test 4: Import Handling
    print("Test 4: Standard Library Import")
    try:
        code = '''import json
data = {"name": "Agent", "version": "1.0"}
print(json.dumps(data, indent=2))'''
        r = requests.post(f'{BASE_URL}/api/execute', json={'code': code}, timeout=5)
        data = r.json()
        success = r.status_code == 200 and data['success'] and 'Agent' in data['stdout']
        print(f"  Status Code: {r.status_code}")
        print(f"  Success: {data['success']}")
        print(f"  Output:\n{data['stdout'][:100]}")
        print(f"  Result: {'PASS' if success else 'FAIL'}\n")
        tests.append(('Import Handling', success))
    except Exception as e:
        print(f"  FAIL - {str(e)[:60]}\n")
        tests.append(('Import Handling', False))
    
    # Test 5: Invalid Request
    print("Test 5: Invalid Request (Empty Code)")
    try:
        r = requests.post(f'{BASE_URL}/api/execute', json={'code': ''}, timeout=5)
        success = r.status_code == 400  # Should reject empty code
        print(f"  Status Code: {r.status_code}")
        print(f"  Response: {r.json()}")
        print(f"  Result: {'PASS' if success else 'FAIL'}\n")
        tests.append(('Invalid Request', success))
    except Exception as e:
        print(f"  FAIL - {str(e)[:60]}\n")
        tests.append(('Invalid Request', False))
    
    # Summary
    passed = sum(1 for _, result in tests if result)
    total = len(tests)
    
    print("="*70)
    print(f"  SUMMARY: {passed}/{total} tests passed")
    print("="*70)
    
    # Print individual results
    print("\n  Test Results:")
    for name, result in tests:
        status = "PASS" if result else "FAIL"
        print(f"    [{status}] - {name}")
    
    print()
    
    return passed == total

if __name__ == '__main__':
    print("\n" + "="*70)
    print("  Starting Python Execution Agent Server in Background...")
    print("="*70)
    
    # Start server in a separate process
    server_process = multiprocessing.Process(target=run_server, daemon=True)
    server_process.start()
    
    try:
        # Run tests
        all_passed = run_tests()
        
        # Cleanup
        server_process.terminate()
        server_process.join(timeout=2)
        
        sys.exit(0 if all_passed else 1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted!")
        server_process.terminate()
        sys.exit(1)
    except Exception as e:
        print(f"\n\nTest failed with error: {e}")
        server_process.terminate()
        sys.exit(1)
