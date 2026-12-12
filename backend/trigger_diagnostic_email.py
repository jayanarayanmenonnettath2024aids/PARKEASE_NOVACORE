import requests
import time

BASE_URL = "https://parkease-backend-isad.onrender.com/api"

def trigger_test():
    print(f"Waiting for Render to deploy new /test-email endpoint...")
    for i in range(12):
        try:
            print(f"[{i+1}/12] Pinging {BASE_URL}/test-email")
            resp = requests.get(f"{BASE_URL}/test-email", timeout=10)
            if resp.status_code == 404:
                print("Endpoint not found yet. Render is still building.")
            else:
                print(f"Response ({resp.status_code}): {resp.text}")
                if resp.status_code in [200, 500]:
                    print("Test Complete.")
                    return
        except Exception as e:
            print(f"Connection failed: {e}")
        time.sleep(10)
    print("Timeout waiting for Render.")

if __name__ == "__main__":
    trigger_test()
