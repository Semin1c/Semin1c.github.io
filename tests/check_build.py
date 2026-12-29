"""Run with Python 3 and Node.js. Checks generated pages without a network."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index", "about", "experience", "projects", "contact")


def check(preview):
    subprocess.run([sys.executable, str(ROOT / "build_site.py"), str(preview)],
                   cwd=preview, check=True)
    assets = set()
    for page in PAGES:
        path = preview / (page + ".html")
        html = path.read_text(encoding="utf-8")
        if html != (ROOT / path.name).read_text(encoding="utf-8"):
            raise ValueError(f"Stale {path.name}. Regenerate the site.")
        assets.update(re.findall(r'assets/[\w./-]+\.(?:png|svg|jpg|webp)', html))
        for block in ('data-mode-block="analyst">', 'data-mode-block="sports" hidden>'):
            if block not in html:
                raise ValueError(f"Missing default or alternate view in {path.name}")
    for image in assets:
        if not (preview / image).is_file() or not (preview / image).stat().st_size:
            raise ValueError(f"Missing preview asset {image}")

    projects = (preview / "projects.html").read_text(encoding="utf-8")
    ids = re.findall(r'<article class="proj" id="([^"]+)"', projects)
    script = projects.split("<script>", 1)[1].split("</script>", 1)[0]
    subprocess.run(["node", "--check"], input=script, text=True, check=True)
    helper = script[script.index("function projectTarget"):script.index("function applyMode")]
    program = """
const assert = require('node:assert/strict');
const document = {getElementById(id) {
  return ids.includes(id) ? {id, matches: s => s === 'article.proj'} : null;
}};
assert(ids.length > 0);
let shared = 0, distinct = 0;
for (const id of ids) {
  const [mode, ...parts] = id.split('-');
  const other = mode === 'sports' ? 'analyst' : 'sports';
  const suffix = parts.join('-');
  const expected = other + '-' + suffix;
  assert.equal(projectTarget('#' + id, mode).id, id);
  assert.equal(projectTarget('#' + suffix, mode).id, id);
  if (ids.includes(expected)) {
    shared++;
    assert.equal(projectTarget('#' + id, other).id, expected);
  } else {
    distinct++;
    assert.equal(projectTarget('#' + id, other), null);
  }
}
assert(shared && distinct);
assert.equal(projectTarget('#%zz', 'sports'), null);
"""
    subprocess.run(["node"], input="const ids=" + json.dumps(ids) + ";\n" + helper + program,
                   text=True, check=True)
    print(f"Verified {len(PAGES)} pages, {len(assets)} assets and {len(ids)} project targets.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        check(Path(tmp))
