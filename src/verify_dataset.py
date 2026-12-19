from pathlib import Path
import hashlib
import sys

EXPECTED = "bf9a529c52cd7de254994a55d087f865d3aefc0ba66790e8ee43a26e7beb6e9c"

if len(sys.argv) != 2:
    raise SystemExit('Usage: python src/verify_dataset.py "path/to/dataset.csv"')

path = Path(sys.argv[1])
actual = hashlib.sha256(path.read_bytes()).hexdigest()

if actual != EXPECTED:
    raise SystemExit("Dataset fingerprint does not match the validated source.")

print("Dataset fingerprint verified.")
