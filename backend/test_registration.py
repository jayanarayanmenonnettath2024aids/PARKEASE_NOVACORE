import requests

BASE_URL = "https://parkease-backend-isad.onrender.com/api"

def test_registration():
    try:
        register_resp = requests.post(
            f"{BASE_URL}/auth/register",
            json={
                "phone": "0000000000",
                "password": "password",
                "name": "Cloud Test User",
                "email": "cloudtest@parkease.com"
            }
        )
        print(f"Registration Response: {register_resp.status_code}")
        print(register_resp.text)
        
        if register_resp.status_code == 201:
             print("Neon DB write successful!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_registration()
