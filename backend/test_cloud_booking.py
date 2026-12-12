import requests
import time

BASE_URL = "https://parkease-backend-isad.onrender.com/api"

def test_cloud_booking():
    print(f"1. Pinging Cloud Backend for Health... ({BASE_URL})")
    start = time.time()
    try:
        health = requests.get(f"{BASE_URL}/health", timeout=30)
        print(f"Health Response: {health.status_code} (took {time.time() - start:.2f}s)")
    except Exception as e:
        print(f"Health Ping Failed: {e}")
        return

    print("\n2. Logging in as JAYANTHI...")
    start = time.time()
    login_resp = requests.post(f"{BASE_URL}/auth/login", json={
        "phone": "9843398325",
        "password": "password" 
    })
    
    if login_resp.status_code != 200:
        print("Login failed, please check credentials. Response:", login_resp.text)
        return

    token = login_resp.json().get("access_token")
    print(f"Login OK (took {time.time() - start:.2f}s). Token retrieved.")
    
    print("\n3. Fetching lots to find an available slot...")
    lots_resp = requests.get(f"{BASE_URL}/parking/lots")
    if lots_resp.status_code != 200:
        print("Failed to fetch lots.", lots_resp.text)
        return
        
    lots = lots_resp.json()
    if not lots:
        print("No parking lots found.")
        return
        
    lot_id = lots[0]["id"]
    slots_resp = requests.get(f"{BASE_URL}/parking/lots/{lot_id}/slots")
    slots_data = slots_resp.json().get("slots", [])
    
    available_slot = next((s for s in slots_data if s["status"] == "available"), None)
    if not available_slot:
        print("No available slots found.")
        return
        
    print(f"\n4. Attempting Cloud Reservation on Slot {available_slot['slot_number']} (ID: {available_slot['id']})...")
    
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "slot_id": available_slot["id"],
        "vehicle_number": "CLOUD 101"
    }
    
    start = time.time()
    try:
        reserve_resp = requests.post(f"{BASE_URL}/booking/reserve", json=payload, headers=headers, timeout=60)
        print(f"Response Code: {reserve_resp.status_code} (took {time.time() - start:.2f}s)")
        print(f"Response Body: {reserve_resp.text}")
    except requests.exceptions.Timeout:
        print(f"CRITICAL TIMEOUT: Connection dropped after {time.time() - start:.2f}s")
    except Exception as e:
        print(f"Reservation Request Failed: {e}")

if __name__ == "__main__":
    test_cloud_booking()
