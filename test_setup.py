#!/usr/bin/env python
"""
Quick test script to verify both servers and CORS are working
"""

import requests
import time
import subprocess
import sys
import os
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent.absolute()

print("╔" + "═" * 58 + "╗")
print("║  Testing AI Mental Health Companion Setup  " + " " * 15 + "║")
print("╚" + "═" * 58 + "╝")
print()

tests_passed = 0
tests_failed = 0

def test(name, func):
    """Run a test"""
    global tests_passed, tests_failed
    try:
        print(f"Testing: {name}...", end=" ")
        func()
        print("✅ PASS")
        tests_passed += 1
        return True
    except AssertionError as e:
        print(f"❌ FAIL: {e}")
        tests_failed += 1
        return False
    except Exception as e:
        print(f"❌ ERROR: {e}")
        tests_failed += 1
        return False

# Test 1: Backend is running
def test_backend_running():
    try:
        r = requests.get('http://localhost:8002/docs', timeout=3)
        assert r.status_code == 200, f"Status {r.status_code}, expected 200"
    except requests.exceptions.ConnectionError:
        raise AssertionError("Backend not running on port 8002")

# Test 2: Frontend is running
def test_frontend_running():
    try:
        r = requests.get('http://localhost:3000/index.html', timeout=3)
        assert r.status_code == 200, f"Status {r.status_code}, expected 200"
    except requests.exceptions.ConnectionError:
        raise AssertionError("Frontend not running on port 3000")

# Test 3: CORS headers are present
def test_cors_headers():
    try:
        r = requests.options('http://localhost:8002/login', timeout=3)
        headers = r.headers
        assert 'access-control-allow-origin' in headers, "Missing CORS header"
    except requests.exceptions.ConnectionError:
        raise AssertionError("Backend not running")

# Test 4: Signup works
def test_signup():
    try:
        r = requests.post('http://localhost:8002/signup',
            json={'email': 'testuser@test.com', 'password': 'testpass123'},
            timeout=3
        )
        assert r.status_code in [200, 400], f"Unexpected status {r.status_code}"
    except requests.exceptions.ConnectionError:
        raise AssertionError("Backend not running")

# Test 5: Login works
def test_login():
    try:
        r = requests.post('http://localhost:8002/login',
            data={'username': 'test@test.com', 'password': 'test123'},
            timeout=3
        )
        assert r.status_code == 200, f"Login failed with status {r.status_code}"
        data = r.json()
        assert 'access_token' in data, "No token in response"
        assert data['token_type'] == 'bearer', "Wrong token type"
    except requests.exceptions.ConnectionError:
        raise AssertionError("Backend not running")

print("Checking if servers are running...")
print("Please make sure both servers are started!")
print()
time.sleep(2)

print("=" * 60)
print("RUNNING TESTS:")
print("=" * 60)
print()

test("Backend is running", test_backend_running)
test("Frontend is running", test_frontend_running)
test("CORS headers present", test_cors_headers)
test("Signup endpoint works", test_signup)
test("Login endpoint works", test_login)

print()
print("=" * 60)
print(f"Results: {tests_passed} passed, {tests_failed} failed")
print("=" * 60)
print()

if tests_failed == 0:
    print("✅ ALL TESTS PASSED!")
    print()
    print("Your app is working correctly!")
    print()
    print("Next steps:")
    print("  1. Open http://localhost:3000 in your browser")
    print("  2. Login with: test@test.com / test123")
    print("  3. Start chatting!")
    sys.exit(0)
else:
    print("❌ Some tests failed!")
    print()
    print("Troubleshooting:")
    print("  1. Make sure both servers are running")
    print("  2. Backend: http://localhost:8002")
    print("  3. Frontend: http://localhost:3000")
    print()
    print("Run: RUN_APP.bat")
    sys.exit(1)
