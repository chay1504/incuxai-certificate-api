"""
Test the IncuXai Certificate Generator API
"""
import requests

# Test the API
response = requests.post(
    "http://localhost:8000/generate-certificate",
    json={"student_name": "John Anderson"}
)

if response.status_code == 200:
    with open("test_output.png", "wb") as f:
        f.write(response.content)
    print(f"✓ Certificate generated! Size: {len(response.content)} bytes")
    print("  Saved to: test_output.png")
else:
    print(f"✗ Error: {response.status_code}")
    print(f"  {response.text}")
