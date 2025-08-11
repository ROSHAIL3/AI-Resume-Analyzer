# Simple auth - replace with DB or OAuth in production
import hashlib

# Hardcoded user store (username -> sha256(password))
_user_store = {
    "admin": hashlib.sha256("admin123".encode()).hexdigest(),
    # add more if needed
}

def check_credentials(username: str, password: str) -> bool:
    if username not in _user_store:
        return False
    pw_hash = hashlib.sha256(password.encode()).hexdigest()
    return pw_hash == _user_store[username]
