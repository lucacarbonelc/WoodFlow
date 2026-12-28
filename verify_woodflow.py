#!/usr/bin/env python3
"""WoodFlow pre-upload verification suite.

Run before uploading index.html and sw.js to GitHub Pages:
    python3 verify_woodflow.py
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(HERE, 'index.html')
SW_PATH = os.path.join(HERE, 'sw.js')

errors = []
def fail(msg):
    errors.append(msg)
    print(f"  [FAIL] {msg}")

def ok(msg):
    print(f"  [OK]   {msg}")

with open(HTML_PATH, 'r', encoding='utf-8') as f:
    html = f.read()

print("1. HTML Structure & Duplicate IDs")
html_no_js = re.sub(r'<script\b[^>]*>.*?</script>', '', html, flags=re.S | re.I)
for tag in ['div', 'section', 'nav', 'main', 'header']:
    o = len(re.findall(rf'<{tag}\b', html_no_js, flags=re.I))
    c = len(re.findall(rf'</{tag}\s*>', html_no_js, flags=re.I))
    if o == c:
        ok(f"<{tag}> balanced ({o}/{c})")
    else:
        fail(f"<{tag}> unbalanced ({o}/{c})")

ids = [i for i in re.findall(r'\bid="([^"]+)"', html) if '${' not in i]
seen, dups = set(), set()
for i in ids:
    if i in seen:
        dups.add(i)
    seen.add(i)
if dups:
    fail(f"Duplicate HTML IDs: {sorted(dups)}")
else:
    ok(f"{len(ids)} static HTML IDs, 0 duplicates")

print("\n2. JavaScript Syntax (node --check)")
scripts = re.findall(r'<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, flags=re.S | re.I)
for idx, code in enumerate(scripts, 1):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as tf:
        tf.write(code)
        tpath = tf.name
    res = subprocess.run(['node', '--check', tpath], capture_output=True, text=True)
    os.unlink(tpath)
    if res.returncode == 0:
        ok(f"inline script #{idx} syntax valid")
    else:
        fail(f"inline script #{idx} syntax error: {res.stderr.strip()}")

print("\n3. MODEL_SCHEMAS Parity & Runtime Invariant Test (all 14 models)")
m3d = set(re.findall(r"if \(modelId === '([^']+)'\)", html))
m_schema_block = re.search(r'const MODEL_SCHEMAS = \{(.+?)\n      \};\n      window\.MODEL_SCHEMAS', html, flags=re.S)
if not m_schema_block:
    fail("MODEL_SCHEMAS block not found")
else:
    ms_keys = set(re.findall(r'^\s{8}([a-zA-Z0-9_]+)\(W, D, H, Ti\)', m_schema_block.group(1), flags=re.M))
    if m3d == ms_keys:
        ok(f"MODEL_SCHEMAS matches buildInfluence3DModel 1-to-1 ({len(ms_keys)} models)")
    else:
        fail(f"Model mismatch — 3D only: {m3d - ms_keys}, Schema only: {ms_keys - m3d}")

    # Actually execute every schema in Node.js across multiple real furniture dimensions!
    runner = f"""
    const window = {{}};
    const MODEL_SCHEMAS = {{{m_schema_block.group(1)}}};
    const cases = [
      [440, 340, 430, 42],
      [640, 360, 1180, 18],
      [1500, 380, 440, 40],
      [1800, 480, 760, 45],
      [2200, 980, 745, 44],
    ];
    let totalChecks = 0;
    const errs = [];
    for (const [id, fn] of Object.entries(MODEL_SCHEMAS)) {{
      for (const dims of cases) {{
        const parts = fn(...dims);
        if (!Array.isArray(parts) || parts.length === 0) errs.push(`${{id}} empty`);
        parts.forEach((p, i) => {{
          totalChecks++;
          for (const k of ['L','W','T','cx','cy','cz']) {{
            if (!Number.isFinite(p[k])) errs.push(`${{id}}[${{i}}].${{k}} = ${{p[k]}}`);
          }}
          if (p.L <= 0 || p.W <= 0 || p.T <= 0) errs.push(`${{id}}[${{i}}] non-positive dim`);
          if (!['primary','accent'].includes(p.role)) errs.push(`${{id}}[${{i}}] bad role ${{p.role}}`);
          if (!['rect','circle'].includes(p.shape)) errs.push(`${{id}}[${{i}}] bad shape ${{p.shape}}`);
          if (p.pTop && p.pBot) {{
            for (const c of [...p.pTop, ...p.pBot]) if (!Number.isFinite(c)) errs.push(`${{id}}[${{i}}] NaN endpoint`);
          }}
        }});
      }}
    }}
    console.log(JSON.stringify({{ models: Object.keys(MODEL_SCHEMAS).length, totalChecks, errs }}));
    """
    res = subprocess.run(['node', '-e', runner], capture_output=True, text=True)
    if res.returncode != 0:
        fail(f"Node schema runner crashed: {res.stderr.strip()}")
    else:
        import json
        out = json.loads(res.stdout.strip())
        if out['errs']:
            fail(f"Schema errors: {out['errs']}")
        else:
            ok(f"{out['models']} models × 5 size presets passed ({out['totalChecks']} part assertions)")

print("\n4. Joinery, Wood Prices & Cloud Sync Safety")
joint_btns = set(re.findall(r'data-joint="([^"]+)"', html))
for map_name in ['JOINT_SHORT', 'JOINT_LONG']:
    m = re.search(rf'const {map_name}\s*=\s*\{{([^}}]+)\}}', html, flags=re.S)
    if m:
        keys = set(re.findall(r'([a-zA-Z0-9_]+)\s*:', m.group(1)))
        if joint_btns.issubset(keys):
            ok(f"{map_name} covers all {len(joint_btns)} joint buttons")
        else:
            fail(f"{map_name} missing: {joint_btns - keys}")
    else:
        fail(f"{map_name} not found")

if 'mortiseTenon' in html:
    fail("Stale 'mortiseTenon' string found!")
else:
    ok("0 stale 'mortiseTenon' strings")

m_sync = re.search(r'const SYNC_DATA_KEYS\s*=\s*\[([^\]]+)\]', html, flags=re.S)
if m_sync:
    skeys = re.findall(r"['\"]([^'\"]+)['\"]", m_sync.group(1))
    bad = [k for k in skeys if any(w in k.lower() for w in ['key', 'token', 'secret', 'pass'])]
    if bad:
        fail(f"Secrets in SYNC_DATA_KEYS: {bad}")
    else:
        ok(f"SYNC_DATA_KEYS clean ({len(skeys)} keys, 0 secrets)")

if os.path.exists(SW_PATH):
    with open(SW_PATH, 'r', encoding='utf-8') as f:
        sw = f.read()
    m_ver = re.search(r"woodflow-v[\d.]+", sw)
    ok(f"sw.js cache version: {m_ver.group(0) if m_ver else 'UNKNOWN'}")

print("\n" + ("PASSED — Ready to upload." if not errors else f"FAILED — {len(errors)} error(s)."))
sys.exit(1 if errors else 0)
