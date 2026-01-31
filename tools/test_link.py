import requests
import time
import subprocess
import sys

def test_handshake():
    print("Starting server...")
    # Start server in background
    process = subprocess.Popen([sys.executable, "server.py"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    try:
        # Wait for server to start
        time.sleep(3)
        
        # Test Health
        print("Testing Health...")
        try:
            r = requests.get("http://localhost:8000/health")
            if r.status_code == 200:
                print("✅ Health Check Passed")
            else:
                print(f"❌ Health Check Failed: {r.status_code}")
        except Exception as e:
            print(f"❌ Connection Failed: {e}")

        # Test Conversion Link
        print("Testing Conversion Link...")
        payload = {
            "source_code": """
            @Test
            public void myTest() {
                driver.get("http://foo.com");
                driver.findElement(By.id("bar")).click();
            }
            """,
            "output_language": "typescript"
        }
        try:
            r = requests.post("http://localhost:8000/convert", json=payload)
            data = r.json()
            code = data.get("converted_code", "")
            if "test('myTest'" in code and "await page.goto" in code and "page.locator('#bar')" in code:
                print("✅ Link & Logic Verification Passed")
                print("Sample Output:\n", code)
            else:
                print(f"❌ Logic Verification Failed. Code returned:\n{code}")
        except Exception as e:
             print(f"❌ Connection Failed: {e}")
             
    finally:
        print("Stopping server...")
        process.terminate()

if __name__ == "__main__":
    test_handshake()
