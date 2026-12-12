import requests

BASE_URL = "https://parkease-backend-isad.onrender.com/api"

def check_user_email():
    print("Logging in with standard credentials...")
    login_resp = requests.post(f"{BASE_URL}/auth/login", json={
        "phone": "9843398325", # JAYANTHI's phone (or whatever they are using)
        "password": "password" 
    })
    
    if login_resp.status_code != 200:
        print("Login failed for JAYANTHI. Let's try Cloud Test User...")
        login_resp = requests.post(f"{BASE_URL}/auth/login", json={
            "phone": "0000000000",
            "password": "password" 
        })
        
    if login_resp.status_code != 200:
        print("Login completely failed. Cannot check email.")
        return
        
    token = login_resp.json().get("access_token")
    
    me_resp = requests.get(f"{BASE_URL}/auth/me", headers={"Authorization": f"Bearer {token}"})
    print("\nUSER PROFILE IN CLOUD DB:")
    print(me_resp.json())

if __name__ == "__main__":
    check_user_email()
