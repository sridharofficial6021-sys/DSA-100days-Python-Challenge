"""Run every day's tests:  python run_all.py   (or: python run_all.py 5  for Day 05 only)"""
import pathlib
import subprocess
import sys

root = pathlib.Path(__file__).parent
files = sorted(root.glob("day*/solutions.py"))
if len(sys.argv) > 1:
    day = f"day{int(sys.argv[1]):02d}"
    files = [f for f in files if f.parent.name.startswith(day)]

failed = 0
for f in files:
    result = subprocess.run([sys.executable, str(f)], capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout.strip())
    else:
        failed += 1
        print(f"FAILED: {f.parent.name}\n{result.stderr}")

print(f"\n{len(files) - failed}/{len(files)} days passing")
sys.exit(1 if failed else 0)
