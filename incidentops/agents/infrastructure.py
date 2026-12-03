from .base import traced
from ..scenarios import load

def run(s):
    return traced(s, "infrastructure", metrics=load(s["scenario"])["metrics"])
