from app.database.database import SessionLocal
from pydantic import EmailStr, ValidationError, TypeAdapter
from app.auth.jwt import hash_passsword, verify_password
from getpass import getpass
from app.models.users_models import Users
from app.models.businesses_models import Businesses
from app.models.bookings_models import Bookings
from app.models.availability_models import Availability
from app.models.services_models import Services

validation = TypeAdapter(EmailStr)


def main():
    while True:
        try:
            name = input("Name: ").strip()
            email = validation.validate_python(input("Email: ").strip())
            password = getpass("Password: ")

            if len(password) < 8:
                print("Your password is too short")
                continue

            password_bytes = password.encode()

            if len(password_bytes) > 72:
                print("Your password is too long")
                continue


            hashed = hash_passsword(password)

            db = SessionLocal()

            try:
                existing = db.query(Users).filter(Users.email == email).first()

                if existing:
                    if not verify_password(password, existing.password_hash):
                        raise ValidationError("Invalid password")

                    existing.role = "admin"
                    db.commit()
                    db.refresh(existing)
                    print(f"Existing user {existing.name} promoted to admin")
                    return 

                new_admin = Users(name=name,
                                  email=email,
                                  password_hash=hashed,
                                  role="admin")

                db.add(new_admin)
                db.commit()
                db.refresh(new_admin)
                print(f"Created admin {name} successfully")
                return

            finally:
                db.close()
        except ValidationError:
            print("Invalid Email")
            
if __name__ == "__main__":
    main()