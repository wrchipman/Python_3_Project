import os
import pickle

import helpers

os.environ.pop("SIGN_KEY", None)
try:
    helpers.signing_key()
except KeyError as exc:
    print("KeyError:", exc)
print(helpers.is_admin("pässword", "password"))
print(helpers.load_settings(pickle.dumps({"max_items": 3})))
print(helpers.load_settings('{"max_items": 3}'))
