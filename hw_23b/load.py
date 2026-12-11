from pathlib import Path

import yaml

blocks = Path("snippets.yml").read_text().split("# snippet ")[1:]
for block in blocks:
    number, text = block.split("\n", 1)
    print(number, yaml.safe_load(text))
