
import subprocess
from pathlib import Path

repository = Path(".")
def git(command):
    return subprocess.check_output(["git"] + command, cwd=repository, text=True).strip()

print("Current branch:", git(["branch", "--show-current"]))
print("Latest commit:", git(["log", "-1", "--oneline"]))
print("Total commits:", git(["rev-list", "--count", "HEAD"]))
print("Changed files:")
print(git(["status", "--short"]) or "Working tree clean")
