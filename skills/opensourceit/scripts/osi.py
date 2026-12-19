#!/usr/bin/env python3
"""osi.py: helper for the opensourceit skill.

Standard library only (Python 3.10+). Subcommands:

  init       create the opensourceit/ working folder from the templates
  prior-art  search GitHub for existing open-source projects (network)
  licenses   check component licences against the project licence
  sweep      find leftovers of the target (names, domains) in a project
  parity     score features.csv and list missing must-haves
  gate       release-readiness check for a project

Run `python3 osi.py <command> --help` for details.
"""

import argparse
import csv
import datetime
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.normpath(os.path.join(HERE, "..", "templates"))
CONFIG = "osi.json"


# --------------------------------------------------------------------------
# helpers

def today():
    return datetime.date.today().isoformat()


def load_config(workdir):
    path = os.path.join(workdir, CONFIG)
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return {}


def read_text(path, limit=1_000_000):
    """Return file text, or None for binary or oversized files."""
    try:
        if os.path.getsize(path) > limit:
            return None
        with open(path, "rb") as fh:
            data = fh.read()
    except OSError:
        return None
    if b"\x00" in data[:8192]:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def md_tables(text):
    """Yield (headers, rows) for each Markdown pipe table in text."""
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        line, sep = lines[i].strip(), lines[i + 1].strip()
        if line.startswith("|") and re.match(r"^\|?\s*:?-{3,}", sep):
            headers = [c.strip() for c in line.strip("|").split("|")]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                cells += [""] * (len(headers) - len(cells))
                rows.append(dict(zip(headers, cells)))
                j += 1
            yield headers, rows
            i = j
        else:
            i += 1


# --------------------------------------------------------------------------
# init

def cmd_init(args):
    workdir = args.dir
    os.makedirs(workdir, exist_ok=True)
    subs = {"{{TARGET}}": args.target, "{{TARGET_URL}}": args.url or "", "{{DATE}}": today()}
    made, kept = [], []
    for name in sorted(os.listdir(TEMPLATES)):
        src = os.path.join(TEMPLATES, name)
        dst = os.path.join(workdir, name)
        if os.path.exists(dst) and not args.force:
            kept.append(name)
            continue
        text = read_text(src)
        if text is None:
            shutil.copyfile(src, dst)
        else:
            for k, v in subs.items():
                text = text.replace(k, v)
            with open(dst, "w", encoding="utf-8") as fh:
                fh.write(text)
        made.append(name)
    cfg_path = os.path.join(workdir, CONFIG)
    cfg = load_config(workdir)
    cfg.setdefault("target", args.target)
    if args.url:
        cfg["url"] = args.url
    avoid = cfg.get("avoid", [])
    for term in [args.target] + ([urllib.parse.urlparse(args.url).hostname] if args.url else []) + (args.avoid or []):
        if term and term not in avoid:
            avoid.append(term)
    if args.url:
        host = urllib.parse.urlparse(args.url).hostname or ""
        if host.startswith("www.") and host[4:] not in avoid:
            avoid.append(host[4:])
    cfg["avoid"] = avoid
    with open(cfg_path, "w", encoding="utf-8") as fh:
        json.dump(cfg, fh, indent=2)
        fh.write("\n")
    print("Created in %s: %s" % (workdir, ", ".join(made) or "nothing new"))
    if kept:
        print("Kept existing: %s (use --force to overwrite)" % ", ".join(kept))
    print("Sweep terms in %s: %s" % (cfg_path, ", ".join(cfg["avoid"])))
    return 0


# --------------------------------------------------------------------------
# prior-art

def github_search(query, limit, sort):
    params = {"q": query, "per_page": str(min(limit, 100))}
    if sort:
        params["sort"] = sort
    if shutil.which("gh"):
        cmd = ["gh", "api", "-X", "GET", "search/repositories"]
        for k, v in params.items():
            cmd += ["-f", "%s=%s" % (k, v)]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode == 0:
            return json.loads(proc.stdout)
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "opensourceit-skill"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def cmd_prior_art(args):
    if args.from_json:
        with open(args.from_json, encoding="utf-8") as fh:
            data = json.load(fh)
    else:
        try:
            data = github_search(args.query, args.limit, args.sort)
        except Exception as exc:  # network, rate limit, auth
            print("GitHub search failed: %s" % exc, file=sys.stderr)
            print("Search by hand at https://github.com/search?type=repositories&q=%s"
                  % urllib.parse.quote(args.query), file=sys.stderr)
            return 2
    items = data.get("items", [])[: args.limit]
    lines = ["", "### GitHub search: `%s` (%s, sorted by %s)" % (args.query, today(), args.sort or "best match"), "",
             "| Project | Licence | Stars | Last push | Description |",
             "| --- | --- | --- | --- | --- |"]
    for it in items:
        lic = (it.get("license") or {}).get("spdx_id") or "none"
        if lic == "NOASSERTION":
            lic = "custom"
        desc = (it.get("description") or "").replace("|", "/").replace("\n", " ")[:120]
        lines.append("| [%s](%s) | %s | %s | %s | %s |" % (
            it.get("full_name"), it.get("html_url"), lic, it.get("stargazers_count", 0),
            (it.get("pushed_at") or "")[:10], desc))
    if not items:
        lines.append("| (no results) | | | | |")
    out = "\n".join(lines) + "\n"
    print(out)
    no_lic = sum(1 for it in items if not it.get("license"))
    if no_lic:
        print("Note: %d result(s) have no licence. Without one, a repo is not open source." % no_lic)
    if args.out:
        with open(args.out, "a", encoding="utf-8") as fh:
            fh.write(out)
        print("Appended to %s. Score the candidates in its table by hand." % args.out)
    return 0


# --------------------------------------------------------------------------
# licenses

PERMISSIVE = {"MIT", "MIT-0", "BSD-2-CLAUSE", "BSD-3-CLAUSE", "0BSD", "ISC", "ZLIB", "UNLICENSE",
              "CC0-1.0", "APACHE-2.0", "PSF-2.0", "PYTHON-2.0", "BSL-1.0", "X11", "BLUEOAK-1.0.0",
              "CC-BY-4.0", "OFL-1.1", "UPL-1.0", "NCSA", "WTFPL"}
SOURCE_AVAILABLE = {"BUSL-1.1", "BSL-1.1", "SSPL-1.0", "ELASTIC-2.0", "COMMONS-CLAUSE",
                    "POLYFORM-NONCOMMERCIAL-1.0.0", "CC-BY-NC-4.0", "CC-BY-NC-SA-4.0", "FSL-1.1-MIT",
                    "FSL-1.1-APACHE-2.0"}
ALIASES = {"APACHE 2.0": "APACHE-2.0", "APACHE2": "APACHE-2.0", "APACHE": "APACHE-2.0",
           "BSD": "BSD-3-CLAUSE", "BSD-3": "BSD-3-CLAUSE", "BSD-2": "BSD-2-CLAUSE",
           "GPLV3": "GPL-3.0", "GPL-3": "GPL-3.0", "GPL3": "GPL-3.0", "GPLV2": "GPL-2.0",
           "AGPLV3": "AGPL-3.0", "AGPL-3": "AGPL-3.0", "LGPLV3": "LGPL-3.0", "LGPLV2.1": "LGPL-2.1",
           "MPL 2.0": "MPL-2.0", "MPL2": "MPL-2.0", "PUBLIC DOMAIN": "UNLICENSE", "BSL": "BUSL-1.1"}


def norm_license(raw):
    s = re.sub(r"[`*_\[\]()]", "", (raw or "")).strip().upper().replace(" / ", " OR ")
    s = ALIASES.get(s, s)
    for suffix in ("-ONLY",):
        if s.endswith(suffix):
            s = s[: -len(suffix)]
    return s


def family(spdx):
    s = spdx
    if s in ("", "-"):
        return "unknown"
    if s in ("PLATFORM", "OS", "SYSTEM"):
        return "platform"
    if s in ("NONE", "NO LICENSE", "NOLICENSE", "UNLICENSED"):
        return "none"
    if s in SOURCE_AVAILABLE or s.startswith("POLYFORM") or "NC" in s.split("-"):
        return "source-available"
    if s in PERMISSIVE:
        return "permissive"
    if s.startswith("MPL") or s.startswith("EPL") or s.startswith("CDDL"):
        return "weak"
    if s.startswith("LGPL"):
        return "lgpl"
    if s.startswith("AGPL"):
        return "agpl"
    if s.startswith("GPL-2.0") and s.endswith("-OR-LATER"):
        return "gpl2+"
    if s.startswith("GPL-2.0") or s == "GPL-2.0":
        return "gpl2"
    if s.startswith("GPL"):
        return "gpl3"
    if s.startswith("CC-BY-SA"):
        return "weak"
    return "custom"


def project_family(spdx):
    f = family(norm_license(spdx))
    if f in ("permissive",):
        return "permissive"
    if f == "weak":
        return "weak"
    if f in ("gpl3", "gpl2+"):
        return "gpl3"
    if f == "agpl":
        return "agpl"
    return f


def check_expr(expr, proj):
    """Check an SPDX expression: OR picks the best option, AND the worst."""
    order = {"OK": 0, "WARN": 1, "FAIL": 2}
    if " OR " in expr:
        results = [check_expr(p.strip(), proj) for p in expr.split(" OR ")]
        return min(results, key=lambda r: order[r[0]])
    if " AND " in expr:
        results = [check_expr(p.strip(), proj) for p in expr.split(" AND ")]
        return max(results, key=lambda r: order[r[0]])
    return check_one(norm_license(expr), proj)


def check_one(dep, proj):
    """Return (level, message) with level in OK, WARN, FAIL."""
    d = family(dep)
    if d == "platform":
        return "OK", "platform API"
    if d == "permissive":
        return "OK", "permissive"
    if d == "unknown":
        return "WARN", "licence not recorded"
    if d == "none":
        return "FAIL", "no licence: not open source, can't be reused"
    if d == "source-available":
        return "FAIL", "source-available, not OSI open source"
    if d == "custom":
        return "WARN", "custom licence: read it and explain in the notes (common for model weights)"
    if d == "weak":
        return "OK", "weak copyleft: keep its files under their licence"
    if d == "lgpl":
        if proj in ("gpl3", "agpl"):
            return "OK", "LGPL into GPL-family"
        return "WARN", "LGPL: link dynamically and let users replace it"
    if d == "gpl2":
        return "FAIL", "GPL-2.0-only is incompatible with %s projects" % proj
    if d in ("gpl3", "gpl2+"):
        if proj in ("gpl3", "agpl"):
            return "OK", "GPL into GPL-family"
        return "FAIL", "GPL dependency would make the whole work GPL"
    if d == "agpl":
        if proj == "agpl":
            return "OK", "AGPL into AGPL"
        if proj == "gpl3":
            return "WARN", "AGPL into GPL-3.0 is allowed (sec. 13) but AGPL network terms apply"
        return "FAIL", "AGPL dependency would make the whole work AGPL"
    return "WARN", "unrecognised"


def scan_dir(root):
    """Collect (component, licence) from installed node and Python packages."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        base = os.path.basename(dirpath)
        if "package.json" in filenames and os.sep + "node_modules" + os.sep in dirpath + os.sep:
            try:
                with open(os.path.join(dirpath, "package.json"), encoding="utf-8") as fh:
                    pkg = json.load(fh)
                lic = pkg.get("license")
                if isinstance(lic, dict):
                    lic = lic.get("type")
                if pkg.get("name"):
                    found.append((pkg["name"], lic or ""))
            except (OSError, ValueError):
                pass
        if base.endswith(".dist-info") and "METADATA" in filenames:
            text = read_text(os.path.join(dirpath, "METADATA")) or ""
            name = re.search(r"^Name: (.+)$", text, re.M)
            lic = re.search(r"^License-Expression: (.+)$", text, re.M) or re.search(r"^License: (.+)$", text, re.M)
            if name:
                found.append((name.group(1).strip(), lic.group(1).strip() if lic else ""))
    return found


def cmd_licenses(args):
    rows = []
    if args.file:
        text = read_text(args.file) or ""
        m = re.search(r"\*\*Project licen[cs]e:\*\*\s*([A-Za-z0-9.\-+]+)", text)
        if not args.project and m:
            args.project = m.group(1)
        for headers, trs in md_tables(text):
            key = next((h for h in headers if h.lower() in ("license", "licence")), None)
            comp = next((h for h in headers if h.lower() in ("component", "project", "name")), None)
            if not key or not comp:
                continue
            for r in trs:
                if r.get(comp):
                    rows.append((re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", r[comp]), r[key]))
    if args.scan:
        rows += scan_dir(args.scan)
    if not args.project:
        print("Give the project licence with --project (e.g. MIT) or a '**Project licence:** X' line.")
        return 2
    proj = project_family(args.project)
    if proj in ("none", "source-available", "unknown", "custom"):
        print("Project licence %r is not an OSI open-source licence this tool knows." % args.project)
        return 2
    if not rows:
        print("No components found. Use a table with Component and License columns, or --scan.")
        return 2
    worst = 0
    order = {"OK": 0, "WARN": 1, "FAIL": 2}
    print("Project licence: %s" % args.project)
    for comp, lic in rows:
        level, msg = check_expr(norm_license(lic), proj)
        worst = max(worst, order[level])
        if level != "OK" or args.verbose:
            print("%-5s %-40s %-16s %s" % (level, comp[:40], lic or "(blank)", msg))
    counts = {}
    for comp, lic in rows:
        lvl = check_expr(norm_license(lic), proj)[0]
        counts[lvl] = counts.get(lvl, 0) + 1
    print("%d component(s): %s" % (len(rows), ", ".join("%d %s" % (v, k) for k, v in sorted(counts.items()))))
    if worst == 2:
        print("Not clean: replace or answer every FAIL before release.")
        return 1
    if worst == 1:
        print("Passes with warnings: answer each WARN in the licence notes.")
    else:
        print("Clean.")
    return 0


# --------------------------------------------------------------------------
# sweep

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".build",
             "DerivedData", "Pods", ".next", "target"}


def load_allow(root):
    path = os.path.join(root, ".osi-allow")
    rules = []
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.split("#", 1)[0].strip()
                if line:
                    rules.append(line)
    return rules


def allowed(rel, lineno, rules):
    for rule in rules:
        if ":" in rule:
            pat, _, ln = rule.rpartition(":")
            if ln.isdigit() and fnmatch.fnmatch(rel, pat) and int(ln) == lineno:
                return True
        elif fnmatch.fnmatch(rel, rule):
            return True
    return False


def find_term(line, term):
    """Yield match starts of term in line, matching inside identifiers for long
    terms and only at word or camelCase boundaries for short ones."""
    low, t = line.lower(), term.lower()
    start = 0
    while True:
        i = low.find(t, start)
        if i < 0:
            return
        start = i + 1
        if len(t) > 4 or not t.isalpha():
            yield i
            continue
        before = line[i - 1] if i > 0 else " "
        after = line[i + len(t)] if i + len(t) < len(line) else " "
        ok_before = not before.isalpha() or (before.islower() and line[i].isupper())
        ok_after = not after.isalpha() or after.isupper()
        if ok_before and ok_after:
            yield i


def sweep(root, terms, exclude, rules):
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, root).replace(os.sep, "/")
            if rel == ".osi-allow" or any(fnmatch.fnmatch(rel, e) for e in exclude):
                continue
            for term in terms:
                if term.lower() in name.lower():
                    hits.append((rel, 0, term, "file name", allowed(rel, 0, rules)))
            text = read_text(path)
            if text is None:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                for term in terms:
                    for _ in find_term(line, term):
                        hits.append((rel, n, term, line.strip()[:120], allowed(rel, n, rules)))
                        break
    return hits


def cmd_sweep(args):
    cfg = load_config(os.path.join(args.path, args.workdir))
    terms = list(dict.fromkeys((args.avoid or []) + cfg.get("avoid", [])))
    if not terms:
        print("No terms to look for. Pass --avoid, or run init so %s/%s lists them." % (args.workdir, CONFIG))
        return 2
    exclude = [args.workdir + "/*"] + (args.exclude or [])
    hits = sweep(args.path, terms, exclude, load_allow(args.path))
    bad = [h for h in hits if not h[4]]
    ok = [h for h in hits if h[4]]
    for rel, n, term, ctx, _ in bad:
        print("%s:%s  [%s]  %s" % (rel, n, term, ctx))
    if ok:
        print("Allowed by .osi-allow: %d mention(s)" % len(ok))
    if bad:
        print("Not clean: %d mention(s) of %s outside %s/. Remove them, or list a "
              "descriptive mention in .osi-allow with a reason." % (len(bad), ", ".join(terms), args.workdir))
        return 1
    print("Clean: no unallowed mentions of %s." % ", ".join(terms))
    return 0


# --------------------------------------------------------------------------
# parity

WEIGHTS = {"must": 3, "should": 2, "could": 1}


def parity(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    errors = []
    need = {"id", "feature", "priority", "acceptance", "status"}
    if rows and not need.issubset(rows[0].keys()):
        errors.append("columns must include: " + ", ".join(sorted(need)))
        return None, errors
    total = got = 0.0
    by = {}
    missing_must = []
    for r in rows:
        p = (r.get("priority") or "").strip().lower()
        s = (r.get("status") or "").strip().lower()
        rid = r.get("id", "?")
        if p not in ("must", "should", "could", "skip"):
            errors.append("%s: priority %r is not must/should/could/skip" % (rid, p))
            continue
        if s not in ("todo", "partial", "done", "skip"):
            errors.append("%s: status %r is not todo/partial/done/skip" % (rid, s))
        if p == "skip" or s == "skip":
            if not (r.get("notes") or "").strip():
                errors.append("%s: skipped rows need a reason in notes" % rid)
            continue
        if p == "must" and not (r.get("acceptance") or "").strip():
            errors.append("%s: must rows need acceptance criteria" % rid)
        w = WEIGHTS[p]
        val = 1.0 if s == "done" else 0.5 if s == "partial" else 0.0
        total += w
        got += w * val
        b = by.setdefault(p, [0, 0])
        b[0] += 1
        b[1] += 1 if s == "done" else 0
        if p == "must" and s != "done":
            missing_must.append("%s %s (%s)" % (rid, r.get("feature", ""), s))
    score = round(100 * got / total) if total else 0
    return {"score": score, "by": by, "missing_must": missing_must,
            "skipped": sum(1 for r in rows if (r.get("priority") or "").lower() == "skip")}, errors


def cmd_parity(args):
    res, errors = parity(args.csv)
    for e in errors:
        print("error: " + e)
    if res is None:
        return 1
    parts = ["%s %d/%d done" % (p, res["by"][p][1], res["by"][p][0]) for p in ("must", "should", "could") if p in res["by"]]
    print("Parity %d/100 (%s; %d skipped on purpose)" % (res["score"], ", ".join(parts), res["skipped"]))
    if res["missing_must"]:
        print("Missing must-haves:")
        for m in res["missing_must"]:
            print("  " + m)
        print("Not shippable yet.")
    else:
        print("All must-haves done.")
    return 1 if errors else 0


# --------------------------------------------------------------------------
# gate

REQUIRED = ["LICENSE", "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md"]


def cmd_gate(args):
    root, wd = args.path, os.path.join(args.path, args.workdir)
    problems, notes = [], []
    for f in REQUIRED:
        if not any(os.path.isfile(os.path.join(root, f + ext)) for ext in ("", ".md", ".txt")):
            problems.append("missing %s" % f)
    for f in ("SPEC.md", "features.csv", "BUILDING_BLOCKS.md", "CLEANROOM_LOG.md", "LEGAL_CHECKLIST.md"):
        if not os.path.isfile(os.path.join(wd, f)):
            problems.append("missing %s/%s" % (args.workdir, f))
    log = read_text(os.path.join(wd, "CLEANROOM_LOG.md")) or ""
    if not re.search(r"^\|\s*S\d+\s*\|[^|]*\|\s*\S*https?://", log, re.M):
        problems.append("CLEANROOM_LOG.md has no logged sources")
    legal = read_text(os.path.join(wd, "LEGAL_CHECKLIST.md")) or ""
    open_items = re.findall(r"^\s*- \[ \] (.+)$", legal, re.M)
    if open_items:
        problems.append("LEGAL_CHECKLIST.md has %d unticked item(s), first: %s" % (len(open_items), open_items[0]))
    fpath = os.path.join(wd, "features.csv")
    if os.path.isfile(fpath):
        res, errors = parity(fpath)
        problems += ["features.csv: " + e for e in errors]
        if res and res["missing_must"]:
            problems.append("must-haves not done: " + "; ".join(res["missing_must"]))
        elif res:
            notes.append("parity %d/100" % res["score"])
    bb = os.path.join(wd, "BUILDING_BLOCKS.md")
    if os.path.isfile(bb):
        import io
        import contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cmd_licenses(argparse.Namespace(file=bb, project=args.project, scan=None, verbose=False))
        if rc != 0:
            problems.append("licence check: " + buf.getvalue().strip().splitlines()[-1])
    cfg = load_config(wd)
    terms = list(dict.fromkeys((args.avoid or []) + cfg.get("avoid", [])))
    if terms:
        hits = [h for h in sweep(root, terms, [args.workdir + "/*"], load_allow(root)) if not h[4]]
        if hits:
            problems.append("sweep: %d unallowed mention(s), first %s:%s" % (len(hits), hits[0][0], hits[0][1]))
    else:
        notes.append("no sweep terms set")
    for n in notes:
        print("note: " + n)
    if problems:
        for p in problems:
            print("FAIL " + p)
        print("Not release-ready.")
        return 1
    print("Release-ready. Making it public is the owner's call.")
    return 0


# --------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(prog="osi.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init", help="create the working folder from templates")
    p.add_argument("target", help="the app being studied, e.g. 'Skydive'")
    p.add_argument("--url", help="the target's public URL (its host is added to sweep terms)")
    p.add_argument("--dir", default="opensourceit", help="working folder (default: opensourceit)")
    p.add_argument("--avoid", action="append", help="extra sweep term (repeatable)")
    p.add_argument("--force", action="store_true", help="overwrite existing files")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("prior-art", help="search GitHub for existing open-source projects")
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--sort", choices=["stars", "updated"], default=None)
    p.add_argument("--out", help="append the results table to this Markdown file")
    p.add_argument("--from-json", help="read a saved GitHub search response instead of calling the API")
    p.set_defaults(func=cmd_prior_art)

    p = sub.add_parser("licenses", help="check component licences against the project licence")
    p.add_argument("file", nargs="?", help="Markdown file with a Component | License table")
    p.add_argument("--project", help="project licence SPDX id, e.g. MIT or Apache-2.0")
    p.add_argument("--scan", help="also scan installed node_modules and Python dist-info under this folder")
    p.add_argument("-v", "--verbose", action="store_true", help="list OK rows too")
    p.set_defaults(func=cmd_licenses)

    p = sub.add_parser("sweep", help="find the target's names and domains in a project")
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("--avoid", action="append", help="term to look for (repeatable); adds to osi.json")
    p.add_argument("--exclude", action="append", help="glob of paths to skip (repeatable)")
    p.add_argument("--workdir", default="opensourceit", help="working folder, skipped by the sweep")
    p.set_defaults(func=cmd_sweep)

    p = sub.add_parser("parity", help="score features.csv")
    p.add_argument("csv")
    p.set_defaults(func=cmd_parity)

    p = sub.add_parser("gate", help="release-readiness check")
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("--workdir", default="opensourceit")
    p.add_argument("--project", help="project licence, if BUILDING_BLOCKS.md doesn't say")
    p.add_argument("--avoid", action="append")
    p.set_defaults(func=cmd_gate)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
