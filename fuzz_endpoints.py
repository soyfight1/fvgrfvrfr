#!/usr/bin/env python3
import requests
import sys

base_url = "http://hackme1.vulnmachines.com:9500"

# Lista de endpoints comunes para CORS challenges
endpoints = [
    "/",
    "/login", 
    "/confidential",
    "/api",
    "/challenge1",
    "/challenge2", 
    "/cors",
    "/cors1",
    "/cors2",
    "/regex",
    "/bypass",
    "/restricted",
    "/secure",
    "/admin",
    "/data",
    "/user",
    "/profile",
    "/account",
    "/dashboard",
    "/home",
    "/test",
    "/demo",
    "/lab",
    "/vulnerable",
    "/vuln",
    "/cors-test",
    "/cors_test",
    "/corstest",
    "/challenge",
    "/ch1",
    "/ch2",
    "/level1",
    "/level2",
    "/flag",
    "/flag1",
    "/flag2"
]

print("Fuzzing endpoints for CORS challenges...")
print("=" * 50)

for endpoint in endpoints:
    try:
        # Test normal request
        url = base_url + endpoint
        headers = {"Origin": "https://evil.com"}
        
        response = requests.get(url, headers=headers, timeout=5)
        
        # Check for different responses (not just "Try Hard")
        if response.status_code == 200:
            content = response.text.strip()
            cors_header = response.headers.get('Access-Control-Allow-Origin', '')
            
            if content != "<h1>Try Hard</h1>" or cors_header:
                print(f"[+] {endpoint}")
                print(f"    Status: {response.status_code}")
                print(f"    Content: {content[:100]}...")
                if cors_header:
                    print(f"    CORS Origin: {cors_header}")
                print()
        
        elif response.status_code != 404:
            print(f"[!] {endpoint} - Status: {response.status_code}")
    
    except Exception as e:
        continue

print("Fuzzing completed!")