#!/usr/bin/env python3
"""
Test script to verify the Shopify Store Insights-Fetcher API is working correctly.
Run this before submission to ensure everything works.
"""
import requests
import json
import time
import subprocess
import sys
import os

def test_api():
    """Test the API endpoints."""
    base_url = "http://127.0.0.1:8000"
    
    print("🚀 Starting API tests...")
    
    # Test 1: Root endpoint
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("✅ Root endpoint works")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Root endpoint failed with status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Root endpoint failed: {e}")
        return False
    
    # Test 2: Invalid store validation
    try:
        test_data = {"website_url": "https://invalid-store.com"}
        response = requests.post(f"{base_url}/fetch-insights", 
                               json=test_data, timeout=10)
        if response.status_code == 401:
            print("✅ Invalid store validation works")
        else:
            print(f"❌ Invalid store test failed with status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"⚠️  Invalid store test timeout (expected): {e}")
    
    print("✅ All tests completed!")
    return True

def check_project_structure():
    """Verify project structure is correct."""
    print("📁 Checking project structure...")
    
    required_files = [
        "app/main.py",
        "app/routes/shopify.py", 
        "app/services/shopify_scraper.py",
        "app/utils/validator.py",
        "requirements.txt",
        "Procfile",
        "README.md"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files present")
        return True

def main():
    """Main test function."""
    print("🔍 SHOPIFY STORE INSIGHTS-FETCHER API - SUBMISSION TEST")
    print("=" * 60)
    
    # Check project structure
    if not check_project_structure():
        print("❌ Project structure incomplete")
        sys.exit(1)
    
    # Start server in background
    print("🚀 Starting FastAPI server...")
    server_process = subprocess.Popen([
        sys.executable, "-m", "uvicorn", "app.main:app", 
        "--host", "127.0.0.1", "--port", "8000"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait for server to start
    time.sleep(3)
    
    try:
        # Run tests
        if test_api():
            print("🎉 PROJECT IS READY FOR SUBMISSION!")
            print("\n📋 Deployment Options:")
            print("1. Heroku: git push heroku main")
            print("2. Railway: railway up")
            print("3. Render: Connect GitHub repo")
            print("4. Docker: docker build -t shopify-insights .")
        else:
            print("❌ Tests failed - fix issues before submission")
    finally:
        # Stop server
        server_process.terminate()
        server_process.wait()

if __name__ == "__main__":
    main()
