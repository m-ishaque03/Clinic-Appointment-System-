from getpass import getpass
from backend.utils.json_storage import add_record, read_json
from werkzeug.security import generate_password_hash

email = input("Admin email: ").strip().lower()
name = input("Admin name: ").strip()
password = getpass("Admin password: ")
if any(user.get("email") == email for user in read_json("users.json")):
    raise SystemExit("An account with that email already exists.")
add_record("users.json", {"name": name, "email": email, "role": "admin", "password_hash": generate_password_hash(password)})
print("Admin account created. You can now log in from /login.")
