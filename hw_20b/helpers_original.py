import os
import pickle

def signing_key():
    return os.environ.get("SIGN_KEY", "changeme")

def is_admin(supplied, expected):
    return supplied == expected

def load_settings(raw_bytes):
    return pickle.loads(raw_bytes)
