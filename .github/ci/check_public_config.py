"""Validate the public IDE configuration contract and local documentation references."""
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[2]
config = json.loads((root / "graspmemoedu-academy.example.json").read_bytes())
origin = urlsplit(config["api_origin"])
assert origin.scheme == "https" and origin.hostname and not origin.username and not origin.password
for field in ("manifest", "data_dir"):
    assert re.fullmatch(r"<[^<>]+>", config[field]), field
for field in ("python", "helper", "packages", "distribution", "jdk"):
    assert re.fullmatch(r"<[^<>]+>", config["code_checker"][field]), field
for page in root.glob("*.md"):
    for url in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", page.read_text(encoding="utf-8-sig")):
        parsed = urlsplit(url)
        if not parsed.scheme and not parsed.netloc and parsed.path:
            path = (page.parent / unquote(parsed.path)).resolve()
            assert path.is_relative_to(root) and path.exists(), url
print("Public IDE configuration and local references passed.")
