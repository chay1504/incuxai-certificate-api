"""
Test script for the Certificate Generator API
"""
import requests
import os

# Test HTML template
test_html = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body {
            width: 800px;
            height: 600px;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #667eea, #764ba2);
            font-family: Georgia, serif;
            margin: 0;
        }
        .cert {
            background: white;
            padding: 60px;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }
        .title {
            font-size: 36px;
            color: #333;
            margin-bottom: 20px;
        }
        .name {
            font-size: 48px;
            color: #667eea;
            font-style: italic;
        }
    </style>
</head>
<body>
    <div class="cert">
        <div class="title">Certificate of Achievement</div>
        <div class="name">{{name}}</div>
    </div>
</body>
</html>
"""

def test_generate_cert():
    """Test the /generate-cert endpoint"""
    url = "http://localhost:8000/generate-cert"
    
    payload = {
        "html": test_html,
        "name": "John Smith",
        "width": 800,
        "height": 600,
        "scale": 2.0
    }
    
    print("Testing /generate-cert endpoint...")
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        # Save the PNG file
        output_path = "test_certificate.png"
        with open(output_path, "wb") as f:
            f.write(response.content)
        print(f"✓ Success! Certificate saved to: {os.path.abspath(output_path)}")
        print(f"  File size: {len(response.content)} bytes")
    else:
        print(f"✗ Error: {response.status_code}")
        print(f"  Response: {response.text}")


def test_generate_cert_base64():
    """Test the /generate-cert-base64 endpoint"""
    url = "http://localhost:8000/generate-cert-base64"
    
    payload = {
        "html": test_html,
        "name": "Jane Doe",
        "width": 800,
        "height": 600
    }
    
    print("\nTesting /generate-cert-base64 endpoint...")
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Success!")
        print(f"  Status: {data['status']}")
        print(f"  Name: {data['name']}")
        print(f"  Base64 length: {len(data['image_base64'])} chars")
    else:
        print(f"✗ Error: {response.status_code}")
        print(f"  Response: {response.text}")


def test_health_check():
    """Test the health check endpoint"""
    url = "http://localhost:8000/"
    
    print("Testing health check endpoint...")
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Success!")
        print(f"  Service: {data['service']}")
        print(f"  Version: {data['version']}")
    else:
        print(f"✗ Error: {response.status_code}")


if __name__ == "__main__":
    print("=" * 50)
    print("Certificate Generator API - Test Suite")
    print("=" * 50)
    print()
    
    test_health_check()
    test_generate_cert()
    test_generate_cert_base64()
    
    print()
    print("=" * 50)
    print("Tests complete!")
    print("=" * 50)
