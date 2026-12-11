import ast
import json
import os
import secrets

print(secrets.compare_digest("été", "été"))
print(ast.literal_eval("[1, 2, 3 + 4]"))
print(os.environ.get("NO_SUCH_VARIABLE_12345"))
print(len(secrets.token_urlsafe(32)))
print(json.loads('{"qty": 4}')["qty"])
