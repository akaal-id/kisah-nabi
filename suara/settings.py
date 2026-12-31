"""API keys: from the environment, or from keys.env in the main folder (lines like NAME=value). Never printed."""
import os

KEYS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "keys.env")


def load():
    return {"voice": {}}


def key(name):
    if os.environ.get(name):
        return os.environ[name].strip()
    if os.path.exists(KEYS):
        for line in open(KEYS, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k.strip() == name and v.strip().strip('"'):
                return v.strip().strip('"')
    return None
