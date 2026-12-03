import json
from pathlib import Path

def load(scenario):
    return json.loads(Path(__file__).with_name("fixtures.json").read_text())[scenario]
