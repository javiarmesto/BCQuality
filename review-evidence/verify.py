"""Check the self-contained evidence snapshot with Python 3. No network access."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
subprocess.run([sys.executable, str(root / "original/verify_packet.py")], check=True)

def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def read(file):
    return json.loads(file.read_bytes())

base = root / "scope-check"
rows = read(base / "outcomes.json")
cases = read(base / "cases.json")
article = next(base.glob("reset-keeps-*.md"))
ref = "microsoft/knowledge/security/" + article.name
assert len(rows) == 9
assert {(r["id"], r["host"]) for r in rows} == {
    (case, host) for case in cases for host in ("claude", "copilot", "codex")
}
assert cases["a83fb1"]["sha256"] == cases["d173e3"]["sha256"]
for r in rows:
    case = base / r["id"]
    review = case / r["host"]
    assert sha(case / "Service.al") == r["input"] == cases[r["id"]]["sha256"]
    assert sha(case / "task.txt") == r["prompt"]
    assert sha(review / "response.txt") == r["response"]
    report = read(review / "response.txt")
    check = read(review / "validation.json")
    assert report["outcome"] == r["outcome"] == "completed"
    assert check["valid"] and r["valid"]
    assert check["leaf"] == report["skill"]["id"] == "al-security-review"
    refs = [a["path"] for f in report["findings"] for a in f["references"]]
    assert check["references"] == refs
    defect = r["id"] == "a83fb1"
    assert r["findings"] == len(report["findings"]) == int(defect)
    assert (ref in refs) == r["cited"] == defect
    assert r["severity"] == ",".join(f["severity"] for f in report["findings"])
    assert r["severity"] == ("major" if defect else "")
    assert r["read"] and ref in check["reads"]
    assert any(e["complete"] and e["path"] == ref and e["sha256"] == sha(article)
               and e["bytes"] == article.stat().st_size
               for e in read(review / "read-evidence.json"))
print("Verified all nine follow-up reviews, including the identical-source control.")
