"""
Security utilities for password hashing and JWT
"""
import argon2


# Use Django's built-in password hashing (which uses PBKDF2 by default)
# For Argon2, Django 3.1+ supports it natively via PASSWORD_HASHERS setting
# We'll configure it in settings if needed

def hash_password(password):
    """Hash password using Argon2"""
    ph = argon2.PasswordHasher()
    return ph.hash(password)


def verify_password(password_hash, password):
    """Verify password against hash"""
    ph = argon2.PasswordHasher()
    try:
        ph.verify(password_hash, password)
        return True
    except argon2.exceptions.VerifyMismatchError:
        return False
