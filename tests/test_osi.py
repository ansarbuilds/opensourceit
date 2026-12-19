"""Tests for skills/opensourceit/scripts/osi.py and the skill's structure."""

import contextlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "opensourceit")
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import osi  # noqa: E402


def run(*argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = osi.main(list(argv))
    return rc, buf.getvalue()


class SkillStructure(unittest.TestCase):
    def frontmatter(self):
        text = open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        self.assertIsNotNone(m, "SKILL.md needs YAML frontmatter")
        fields = {}
        for line in m.group(1).splitlines():
            if re.match(r"^[a-z-]+:", line):
                k, _, v = line.partition(":")
                fields[k] = v.strip()
        return text, fields

    def test_frontmatter_follows_agent_skills_spec(self):
        text, f = self.frontmatter()
        self.assertEqual(f["name"], "opensourceit")
        self.assertEqual(f["name"], os.path.basename(SKILL))
        self.assertRegex(f["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertTrue(0 < len(f["description"]) <= 1024)
        self.assertLessEqual(len(f.get("compatibility", "")), 500)
        self.assertLess(len(text.splitlines()), 500)

    def test_linked_files_exist(self):
        text, _ = self.frontmatter()
        for link in re.findall(r"\]\(((?:references|templates|scripts)/[^)]+)\)", text):
            self.assertTrue(os.path.isfile(os.path.join(SKILL, link)), link)

    def test_no_em_dashes(self):
        # Our own writing avoids em dashes. Raw search results quoted in an
        # example's PRIOR_ART.md are other people's words, so they are skipped.
        for dirpath, _, files in os.walk(ROOT):
            if ".git" in dirpath:
                continue
            for name in files:
                if name == "PRIOR_ART.md" and "examples" in dirpath:
                    continue
                if name.endswith((".md", ".py", ".csv", ".json", ".sh")):
                    path = os.path.join(dirpath, name)
                    self.assertNotIn("\u2014", open(path, encoding="utf-8").read(), path)


class Commands(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.wd = os.path.join(self.tmp, "opensourceit")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_init_creates_templates_and_config(self):
        rc, out = run("init", "Acme Notes", "--url", "https://www.acme.example/notes", "--dir", self.wd)
        self.assertEqual(rc, 0, out)
        for name in ("SPEC.md", "features.csv", "CLEANROOM_LOG.md", "PRIOR_ART.md"):
            self.assertTrue(os.path.isfile(os.path.join(self.wd, name)))
        cfg = json.load(open(os.path.join(self.wd, "osi.json")))
        self.assertIn("Acme Notes", cfg["avoid"])
        self.assertIn("www.acme.example", cfg["avoid"])
        self.assertIn("acme.example", cfg["avoid"])
        self.assertIn("Acme Notes", open(os.path.join(self.wd, "PRIOR_ART.md")).read())

    def test_init_keeps_existing_files(self):
        run("init", "Acme", "--dir", self.wd)
        spec = os.path.join(self.wd, "SPEC.md")
        open(spec, "w").write("mine")
        run("init", "Acme", "--dir", self.wd)
        self.assertEqual(open(spec).read(), "mine")

    def test_parity_scores_and_validates(self):
        p = os.path.join(self.tmp, "f.csv")
        open(p, "w").write(
            "id,feature,priority,acceptance,status,notes\n"
            "F1,a,must,x,done,\n"
            "F2,b,must,x,partial,\n"
            "F3,c,could,x,todo,\n"
            "F4,d,skip,,skip,their catalogue\n")
        res, errors = osi.parity(p)
        self.assertEqual(errors, [])
        self.assertEqual(res["score"], round(100 * 4.5 / 7))
        self.assertEqual(len(res["missing_must"]), 1)

    def test_parity_flags_missing_reasons(self):
        p = os.path.join(self.tmp, "f.csv")
        open(p, "w").write("id,feature,priority,acceptance,status,notes\nF1,a,must,,todo,\nF2,b,skip,,skip,\n")
        _, errors = osi.parity(p)
        self.assertEqual(len(errors), 2)

    def test_licence_rules(self):
        P = osi.project_family
        cases = [
            ("MIT", "MIT", "OK"), ("Apache-2.0", "MIT", "OK"), ("GPL-3.0-only", "MIT", "FAIL"),
            ("GPL-3.0-or-later", "GPL-3.0-or-later", "OK"), ("GPL-2.0-only", "GPL-3.0-or-later", "FAIL"),
            ("LGPL-2.1-or-later", "Apache-2.0", "WARN"), ("AGPL-3.0", "MIT", "FAIL"),
            ("AGPL-3.0", "AGPL-3.0", "OK"), ("none", "MIT", "FAIL"), ("BUSL-1.1", "MIT", "FAIL"),
            ("SSPL-1.0", "AGPL-3.0", "FAIL"), ("custom", "MIT", "WARN"), ("platform", "MIT", "OK"),
            ("MPL-2.0", "MIT", "OK"), ("Apache-2.0 AND MIT", "Apache-2.0", "OK"),
            ("MIT OR GPL-3.0", "MIT", "OK"), ("MIT AND GPL-3.0", "MIT", "FAIL"), ("OFL-1.1", "MIT", "OK"),
        ]
        for dep, proj, want in cases:
            got = osi.check_expr(osi.norm_license(dep), P(proj))[0]
            self.assertEqual(got, want, "%s in %s" % (dep, proj))

    def test_licenses_reads_markdown_table(self):
        p = os.path.join(self.tmp, "BB.md")
        open(p, "w").write("**Project licence:** MIT\n\n| Feature | Component | URL | License | Last release | Why |\n"
                           "| --- | --- | --- | --- | --- | --- |\n| F1 | [libA](https://x) | u | MIT | 1 | y |\n"
                           "| F2 | libB | u | GPL-3.0 | 1 | y |\n")
        rc, out = run("licenses", p)
        self.assertEqual(rc, 1)
        self.assertIn("libB", out)

    def test_licenses_scans_installed_packages(self):
        nm = os.path.join(self.tmp, "node_modules", "left-pad")
        os.makedirs(nm)
        json.dump({"name": "left-pad", "license": "WTFPL"}, open(os.path.join(nm, "package.json"), "w"))
        di = os.path.join(self.tmp, "site", "foo-1.0.dist-info")
        os.makedirs(di)
        open(os.path.join(di, "METADATA"), "w").write("Name: foo\nLicense-Expression: AGPL-3.0-only\n")
        rc, out = run("licenses", "--scan", self.tmp, "--project", "MIT")
        self.assertEqual(rc, 1)
        self.assertIn("foo", out)

    def test_sweep_finds_and_allows(self):
        run("init", "Skydive", "--url", "https://openai.com/x", "--dir", self.wd, "--avoid", "Sky")
        src = os.path.join(self.tmp, "src")
        os.makedirs(src)
        open(os.path.join(src, "a.swift"), "w").write(
            "let SkydiveButton = 1\n// skyline and skyward are fine\nlet openSky = 2\n// docs: openai.com\n")
        rc, out = run("sweep", self.tmp)
        self.assertEqual(rc, 1)
        self.assertIn("a.swift:1", out)
        self.assertIn("a.swift:3", out)
        self.assertIn("a.swift:4", out)
        self.assertNotIn("a.swift:2", out)
        open(os.path.join(self.tmp, ".osi-allow"), "w").write(
            "src/a.swift:1  # test\nsrc/a.swift:3\nsrc/a.swift:4  # compat docs\n")
        rc, out = run("sweep", self.tmp)
        self.assertEqual(rc, 0, out)

    def test_sweep_ignores_workdir(self):
        run("init", "Skydive", "--dir", self.wd)
        rc, out = run("sweep", self.tmp)
        self.assertEqual(rc, 0, out)

    def test_prior_art_from_saved_json(self):
        p = os.path.join(self.tmp, "s.json")
        json.dump({"items": [
            {"full_name": "a/b", "html_url": "https://github.com/a/b", "license": {"spdx_id": "MIT"},
             "stargazers_count": 5, "pushed_at": "2026-12-01T00:00:00Z", "description": "x | y"},
            {"full_name": "c/d", "html_url": "https://github.com/c/d", "license": None,
             "stargazers_count": 1, "pushed_at": "2026-01-01T00:00:00Z", "description": None}]}, open(p, "w"))
        out_md = os.path.join(self.tmp, "PRIOR_ART.md")
        rc, out = run("prior-art", "thing", "--from-json", p, "--out", out_md)
        self.assertEqual(rc, 0)
        text = open(out_md).read()
        self.assertIn("[a/b](https://github.com/a/b) | MIT | 5", text)
        self.assertIn("| none |", text)
        self.assertIn("x / y", text)

    def test_gate_on_empty_project_fails(self):
        run("init", "Acme", "--dir", self.wd)
        rc, out = run("gate", self.tmp)
        self.assertEqual(rc, 1)
        self.assertIn("missing LICENSE", out)

    def test_gate_passes_on_complete_project(self):
        run("init", "Acme", "--dir", self.wd)
        for f in ("LICENSE", "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md"):
            open(os.path.join(self.tmp, f), "w").write("x\n")
        open(os.path.join(self.wd, "features.csv"), "w").write(
            "id,feature,priority,acceptance,status,notes\nF1,a,must,x,done,\n")
        open(os.path.join(self.wd, "CLEANROOM_LOG.md"), "w").write(
            "| # | Date | Source (URL) | Type | What | By |\n| --- | --- | --- | --- | --- | --- |\n"
            "| S1 | 2026-01-01 | https://example.com/docs | docs | facts | me |\n")
        legal = os.path.join(self.wd, "LEGAL_CHECKLIST.md")
        open(legal, "w").write(open(legal).read().replace("- [ ]", "- [x]"))
        open(os.path.join(self.wd, "BUILDING_BLOCKS.md"), "w").write(
            "**Project licence:** MIT\n\n| Feature | Component | URL | License | Last release | Why |\n"
            "| --- | --- | --- | --- | --- | --- |\n| F1 | libA | u | MIT | 1 | y |\n")
        rc, out = run("gate", self.tmp)
        self.assertEqual(rc, 0, out)


class Example(unittest.TestCase):
    def test_skydive_example_files_check_out(self):
        ex = os.path.join(ROOT, "examples", "skydive")
        res, errors = osi.parity(os.path.join(ex, "features.csv"))
        self.assertEqual(errors, [])
        rc, out = run("licenses", os.path.join(ex, "BUILDING_BLOCKS.md"))
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main()
