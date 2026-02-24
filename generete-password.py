import secrets
import string

chars = string.ascii_letters + string.digits + "@#$%^&*"
password = ''.join(secrets.choice(chars) for _ in range(12))
print("secure password",password)