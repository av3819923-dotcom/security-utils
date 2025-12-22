import hashlib
import random
import string

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(chars) for _ in range(length))

def calculate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()
