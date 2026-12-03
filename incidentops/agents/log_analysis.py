from .base import traced
from ..scenarios import load

def run(s):
    return traced(s, "log_analysis", logs=load(s["scenario"])["logs"])
