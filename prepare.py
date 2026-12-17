"""Recreate the six-player source tree without changing any existing checkout."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
src = root / "src"
src.mkdir()
def git(*args, cwd=src):
    subprocess.run(["git", *args], cwd=cwd, check=True)

git("init")
git("remote", "add", "origin", "https://github.com/JRickey/BattleShip.git")
git("fetch", "--depth=1", "origin", "92009f4cbdc02a7363accecc2c116d532652f7a7")
git("checkout", "--detach", "FETCH_HEAD")
git("submodule", "update", "--init", "--recursive", "--depth=1", "--jobs=4")
for name, path in [("port", src), ("decomp", src/"decomp"), ("libultraship", src/"libultraship")]:
    git("apply", "--whitespace=nowarn", str(root / (name + ".patch")), cwd=path)
print("Ready to build in", src)
