import json
import os
import secrets


# Hard-coded fallback secret: a missing variable silently became a known key.
def signing_key():
    return os.environ["SIGN_KEY"]


# Timing attack: == stops at the first different character.
def is_admin(supplied, expected):
    # Compare bytes: compare_digest rejects non-ASCII str.
    return secrets.compare_digest(supplied.encode(), expected.encode())


# Unsafe deserialisation: unpickling untrusted bytes can run any code.
def load_settings(raw_bytes):
    try:
        data = json.loads(raw_bytes)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    limit = data.get("max_items")
    if isinstance(limit, bool) or not isinstance(limit, int):
        return None
    return data
