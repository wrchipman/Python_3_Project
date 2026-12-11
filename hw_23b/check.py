import yaml

for name in ("kennel_original.yml", "kennel_fixed.yml"):
    with open(name) as handle:
        flow = yaml.safe_load(handle)
    steps = flow["jobs"]["checks"]["steps"]
    # YAML 1.1 reads the key "on" as the boolean True.
    print(name)
    print("  triggers:", sorted(flow[True]))
    print("  steps:", [step.get("name") or step["uses"] for step in steps])
    versions = [s["with"]["python-version"] for s in steps if "with" in s]
    print("  python-version:", repr(versions[0]))
