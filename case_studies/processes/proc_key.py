"""Frozen keys of the six process cases (cases/*.json, written + independently checked before any model run)."""
import json, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
CASES = {c['id']: c for c in (json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, 'cases', '*.json'))))}
def prompt(k): return CASES[k]['prompt']
