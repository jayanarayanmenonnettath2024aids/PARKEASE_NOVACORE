from app import app
from models import db, User

def patch_emails():
    with app.app_context():
        users = User.query.filter((User.email == None) | (User.email == '')).all()
        count = 0
        for u in users:
            u.email = "ejayanth2006@gmail.com"
            count += 1
            
        print(f"Assigning default emails to {count} users...")
        db.session.commit()
        print("Done!")

if __name__ == "__main__":
    patch_emails()
