#!/usr/bin/env python3
"""
validate_project.py - Skill 169: meditation-music-composition
=============================================================

Validates the 8-File Contract and structural integrity of the skill project.
Designed for CI: exit 0 = pass, exit 1 = fail.

Usage:
    python tools/validate_project.py
    python tools/validate_project.py --verbose
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# The 8-File Contract: mandatory files for a production-grade skill.
REQUIRED_FILES: List[str] = [
    "CLAUDE.md",
    "PROJECT-detail.md",
    "PROJECT-DEVELOPMENT-PHASE-TRACKING.md",
    "README.md",
    "SECOND-KNOWLEDGE-BRAIN.md",
    "skills/main.md",
    "tools/knowledge_updater.py",
    "tools/test_knowledge_updater.py",
    "tools/run_test_scenarios.py",
    "tools/validate_project.py",
    "tests/test-scenarios.md",
    "tests/TEST_RESULTS.md",
]

# Required sub-skill set.
EXPECTED_SUBSKILLS = {
    "sub-gather-requirements",
    "sub-evidence-collector",
    "sub-core-analysis",
    "sub-knowledge-updater",
    "sub-advisor",
}

# Infrastructure files (open-source standard).
INFRA_FILES: List[str] = [
    "LICENSE",
    ".gitignore",
    "requirements.txt",
    "pyproject.toml",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
]


class ValidationReport:
    """Collects pass/fail results with details."""

    def __init__(self) -> None:
        self.passed: int = 0
        self.failed: int = 0
        self.failures: List[str] = []

    def ok(self, label: str) -> None:
        self.passed += 1

    def fail(self, label: str, detail: str = "") -> None:
        self.failed += 1
        self.failures.append(f"{label}: {detail}" if detail else label)

    def require(self, cond: bool, label: str, detail: str = "") -> None:
        if cond:
            self.ok(label)
        else:
            self.fail(label, detail)

    @property
    def total(self) -> int:
        return self.passed + self.failed

    def exit_code(self) -> int:
        return 1 if self.failed > 0 else 0

    def print_report(self, verbose: bool = False) -> None:
        print(f"[validate_project] {self.passed}/{self.total} checks passed")
        if self.failures:
            for f in self.failures:
                print(f"  - FAIL: {f}")
        elif verbose:
            for i in range(self.passed):
                print(f"  - PASS check #{i+1}")
        if self.failed == 0:
            print("[OK] 8-File Contract validated - all checks passed")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def check_file_encoding(path: Path, report: ValidationReport) -> None:
    """Verify file is UTF-8 without BOM."""
    raw = path.read_bytes()
    has_bom = raw[:3] == b"\xef\xbb\xbf"
    report.require(not has_bom, f"encoding: {path.name} no-BOM")
    try:
        raw.decode("utf-8")
        report.ok(f"encoding: {path.name} valid UTF-8")
    except UnicodeDecodeError:
        report.fail(f"encoding: {path.name} valid UTF-8", "decode error")


def validate(report: ValidationReport) -> None:
    root = PROJECT_ROOT
    skills = root / "skills"

    # ---- 1. Required files exist ----
    for f in REQUIRED_FILES:
        report.require((root / f).exists(), f"file present: {f}")

    # ---- 2. Infrastructure files ----
    for f in INFRA_FILES:
        report.require((root / f).exists(), f"infra file present: {f}")

    # ---- 3. Sub-skill set ----
    subs = sorted(skills.glob("sub-*.md"))
    got_subs = {s.stem for s in subs}
    report.require(
        got_subs == EXPECTED_SUBSKILLS,
        "sub-skill set exact match",
        f"got {got_subs}",
    )
    report.require(len(subs) >= 5, "at least 5 sub-skills", f"found {len(subs)}")

    # ---- 4. Frontmatter in all skill files ----
    fm_re = re.compile(r"^---\s*\n(.*?\n)---", re.S)
    all_skill_files = sorted(skills.glob("*.md"))
    for s in all_skill_files:
        txt = read(s)
        m = fm_re.search(txt)
        report.require(bool(m), f"{s.name}: frontmatter present")
        if m:
            fm = m.group(1)
            report.require("name:" in fm, f"{s.name}: frontmatter has name")
            report.require("description:" in fm, f"{s.name}: frontmatter has description")

    # ---- 5. Required sections in sub-skills ----
    required_sections = ["Role & Persona", "Workflow", "Output Format", "Quality Gates"]
    for s in subs:
        txt = read(s)
        for sec in required_sections:
            report.require(sec in txt, f"{s.name}: section '{sec}'")

    # ---- 6. main.md sections ----
    main_txt = read(root / "skills" / "main.md")
    for sec in ["Role & Persona", "Quality Gates", "Graceful Degradation",
                "Sub-skills Available", "Output Format", "Tools"]:
        report.require(sec in main_txt, f"main.md: section '{sec}'")
    report.require("Pre-Flight" in main_txt, "main.md: Pre-Flight language detection")
    report.require("LIMITATION" in main_txt, "main.md: LIMITATION banner")
    report.require("Harness Execution Protocol" in main_txt, "main.md: harness protocol heading")

    # ---- 7. Quality gate coverage in main.md ----
    gates = ["U1", "U2", "U3", "U4", "U5", "U6", "G1", "G2", "G3", "G4"]
    for g in gates:
        report.require(g in main_txt, f"main.md: gate {g} present")

    # ---- 8. Verdict categories ----
    verdicts = [
        "Evidence-Based Composition",
        "Promising (emerging evidence)",
        "Limited Evidence (traditional)",
        "Inconclusive",
    ]
    adv_txt = read(root / "skills" / "sub-advisor.md")
    for v in verdicts:
        report.require(v in adv_txt or v in main_txt, f"verdict present: {v}")

    # ---- 9. Knowledge base content ----
    brain = read(root / "SECOND-KNOWLEDGE-BRAIN.md")
    report.require("Tier 1" in brain, "brain: Tier 1 label")
    report.require("Tier 4" in brain, "brain: Tier 4 label")
    dois = re.findall(r"10\.\d{4,9}/[^\s|]+", brain)
    report.require(len(dois) >= 4, "brain: >=4 DOI-cited references", f"found {len(dois)}")
    for sec in ["## 1. Core Concepts", "## 2. Key Research Papers",
                "## 4. Authoritative Data Sources", "## 6. Self-Update Protocol",
                "## 7. Knowledge Update Log"]:
        report.require(sec in brain, f"brain: section '{sec}'")

    # ---- 10. knowledge_updater.py content ----
    ku = read(root / "tools" / "knowledge_updater.py")
    for token in ["KNOWLEDGE_CONFIG", "sha256", "score_entry", "--dry-run",
                  "logging", "def main", "from __future__"]:
        report.require(token in ku, f"knowledge_updater: '{token}'")

    # ---- 11. PDPT markers ----
    pdpt = read(root / "PROJECT-DEVELOPMENT-PHASE-TRACKING.md")
    for marker in ["100%", "Phase 0", "Phase 5", "PRODUCTION READY"]:
        report.require(marker in pdpt, f"PDPT: '{marker}'")

    # ---- 12. README + PROJECT-detail ----
    readme = read(root / "README.md")
    report.require("Usage" in readme, "README: Usage section")
    report.require("License" in readme or "MIT" in readme, "README: license mention")
    pd = read(root / "PROJECT-detail.md")
    report.require("Harness Architecture" in pd, "PROJECT-detail: harness architecture")
    report.require("Idea (Vietnamese)" in pd, "PROJECT-detail: Idea (Vietnamese)")

    # ---- 13. Encoding checks on key files ----
    for f in ["CLAUDE.md", "skills/main.md", "SECOND-KNOWLEDGE-BRAIN.md",
              "tools/knowledge_updater.py"]:
        check_file_encoding(root / f, report)

    # ---- 14. pyproject.toml ----
    pp = read(root / "pyproject.toml")
    report.require("[project]" in pp, "pyproject.toml: [project] table")
    report.require("meditation-music-composition" in pp, "pyproject.toml: project name")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate 8-File Contract for Skill 169.")
    parser.add_argument("--verbose", action="store_true", help="Show all passing checks.")
    args = parser.parse_args()

    report = ValidationReport()
    validate(report)
    report.print_report(verbose=args.verbose)
    return report.exit_code()


if __name__ == "__main__":
    sys.exit(main())