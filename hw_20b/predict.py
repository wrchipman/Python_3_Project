import ast
import json
import os
import secrets

try:
    print(secrets.compare_digest("été", "été"))
except (TypeError, ValueError) as exc:
    print(type(exc).__name__)
try:
    print(ast.literal_eval("[1, 2, 3 + 4]"))
except (TypeError, ValueError) as exc:
    print(type(exc).__name__)
print(os.environ.get("NO_SUCH_VARIABLE_12345"))
print(len(secrets.token_urlsafe(32)))
print(json.loads('{"qty": 4}')["qty"])
