#!/usr/bin/env python3
"""
run_test_scenarios.py - Skill 169: meditation-music-composition
================================================================

Production-grade structural & content validator. Verifies the 8-File Contract,
sub-skill content, knowledge base, test scenarios, quality-gate coverage,
and domain-specific content depth.

Exit code 0 = all checks pass, non-zero = failures.
CI-ready: designed to run in GitHub Actions.

Usage:
    python tools/run_test_scenarios.py
    python tools/run_test_scenarios.py --verbose
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILLS = PROJECT_ROOT / "skills"

# Domain gates (from main.md)
DOMAIN_GATES = [
    {"id": "G1", "check": "Target brain-wave band & entrainment frequency stated with formula/method (Hz)",
     "fix": "Define band + entrainment method"},
    {"id": "G2", "check": "Solfeggio frequencies flagged as traditional/low-evidence if used",
     "fix": "Flag Solfeggio evidence level"},
    {"id": "G3", "check": "Music-therapy evidence (Cochrane/AMTA) cited for the therapeutic goal",
     "fix": "Fetch therapy evidence"},
    {"id": "G4", "check": "Contraindications (e.g. epilepsy with binaural) present before recommendation",
     "fix": "Prepend contraindications"},
]
ALL_GATES = ["U1", "U2", "U3", "U4", "U5", "U6"] + [g["id"] for g in DOMAIN_GATES]

VERDICTS = [
    "Evidence-Based Composition",
    "Promising (emerging evidence)",
    "Limited Evidence (traditional)",
    "Inconclusive",
]


class TestReport:
    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0
        self.failures: List[str] = []

    def ok(self) -> None:
        self.passed += 1

    def fail(self, label: str, detail: str = "") -> None:
        self.failed += 1
        self.failures.append(f"{label}: {detail}" if detail else label)

    def require(self, cond: bool, label: str, detail: str = "") -> None:
        if cond:
            self.ok()
        else:
            self.fail(label, detail)

    @property
    def total(self) -> int:
        return self.passed + self.failed

    def exit_code(self) -> int:
        return 1 if self.failed > 0 else 0


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def run_checks(report: TestReport) -> None:
    root = PROJECT_ROOT

    # ---- 1. File structure ----
    REQUIRED = [
        "CLAUDE.md", "PROJECT-detail.md", "PROJECT-DEVELOPMENT-PHASE-TRACKING.md",
        "README.md", "SECOND-KNOWLEDGE-BRAIN.md", "skills/main.md",
        "tools/knowledge_updater.py", "tools/test_knowledge_updater.py",
        "tools/run_test_scenarios.py", "tools/validate_project.py",
        "tests/test-scenarios.md", "tests/TEST_RESULTS.md",
        "LICENSE", ".gitignore", "requirements.txt", "pyproject.toml",
    ]
    for f in REQUIRED:
        report.require((root / f).exists(), f"file present: {f}")

    subs = sorted(SKILLS.glob("sub-*.md"))
    report.require(len(subs) >= 5, "at least 5 sub-skills", f"found {len(subs)}")
    expected_subs = {"sub-gather-requirements", "sub-evidence-collector",
                     "sub-core-analysis", "sub-knowledge-updater", "sub-advisor"}
    got_subs = {s.stem for s in subs}
    report.require(got_subs == expected_subs, "sub-skill set", f"got {got_subs}")

    # ---- 2. Frontmatter + sections ----
    FM = re.compile(r"^---\s*\n(.*?\n)---", re.S)
    for s in subs:
        txt = read(s)
        m = FM.search(txt)
        report.require(bool(m), f"{s.name}: frontmatter")
        if m:
            report.require("name:" in m.group(1) and "description:" in m.group(1),
                           f"{s.name}: name+description")
        for sec in ["Role & Persona", "Workflow", "Output Format", "Quality Gates"]:
            report.require(sec in txt, f"{s.name}: section {sec}")

    main_txt = read(root / "skills" / "main.md")
    for sec in ["Role & Persona", "Quality Gates", "Graceful Degradation",
                "Sub-skills Available", "Output Format"]:
        report.require(sec in main_txt, f"main.md: section {sec}")
    report.require("Harness Execution Protocol" in main_txt, "main.md: harness workflow heading")
    report.require("Pre-Flight" in main_txt, "main.md: pre-flight language detection")
    report.require("LIMITATION" in main_txt, "main.md: limitation banner")

    # ---- 3. Quality gate coverage ----
    for g in ALL_GATES:
        report.require(g in main_txt, f"main.md: gate {g} present")
    adv = read(root / "skills" / "sub-advisor.md")
    for v in VERDICTS:
        report.require(v in adv or v in main_txt, f"advisor/verdict {v} present")

    # ---- 4. Knowledge base ----
    brain = read(root / "SECOND-KNOWLEDGE-BRAIN.md")
    report.require("Tier 1" in brain and "Tier 4" in brain, "brain: evidence hierarchy tiers")
    dois = re.findall(r"10\.\d{4,9}/[^\s|]+", brain)
    report.require(len(dois) >= 4, "brain: >=4 DOI-cited references", f"found {len(dois)}")
    for sec in ["## 1. Core Concepts", "## 2. Key Research Papers",
                "## 4. Authoritative Data Sources", "## 6. Self-Update Protocol"]:
        report.require(sec in brain, f"brain: section {sec}")
    report.require("Brain-Wave Bands" in brain or "brain-wave" in brain.lower(),
                   "brain: brain-wave bands present")
    report.require("Solfeggio" in brain, "brain: Solfeggio section")
    report.require("Contraindications" in brain or "contraindication" in brain.lower(),
                   "brain: contraindications present")
    report.require("HRV" in brain, "brain: HRV outcome metric")

    # ---- 5. test-scenarios ----
    sc = read(root / "tests" / "test-scenarios.md")
    report.require(sc.count("Scenario") >= 5, "scenarios: >=5",
                   f"found {sc.count('Scenario')}")
    report.require("degraded" in sc.lower() or "missing" in sc.lower(),
                   "scenarios: degraded case")
    report.require("conflict" in sc.lower() or "compare" in sc.lower(),
                   "scenarios: comparison/conflict case")
    for g in ["G1", "G2", "G3", "G4"]:
        report.require(g in sc, f"scenarios: gate {g} referenced")
    for v in VERDICTS:
        report.require(v in sc, f"scenarios: verdict '{v}' referenced")

    # ---- 6. knowledge_updater.py ----
    ku = read(root / "tools" / "knowledge_updater.py")
    for token in ["KNOWLEDGE_CONFIG", "sha256", "score_entry", "--dry-run",
                   "logging", "from __future__"]:
        report.require(token in ku, f"knowledge_updater: {token}")

    # ---- 7. validate_project.py ----
    vp = read(root / "tools" / "validate_project.py")
    report.require("REQUIRED_FILES" in vp, "validate_project: REQUIRED_FILES")
    report.require("def main" in vp, "validate_project: main function")

    # ---- 8. PDPT + README + PROJECT-detail ----
    pdpt = read(root / "PROJECT-DEVELOPMENT-PHASE-TRACKING.md")
    report.require("100%" in pdpt, "PDPT: 100% markers")
    report.require("Phase 5" in pdpt, "PDPT: Phase 5")
    report.require("PRODUCTION READY" in pdpt, "PDPT: production ready")
    readme = read(root / "README.md")
    report.require("Usage" in readme, "README: usage")
    report.require("MIT" in readme or "License" in readme, "README: license")
    pd = read(root / "PROJECT-detail.md")
    report.require("Idea (Vietnamese)" in pd, "PROJECT-detail: Idea (Vietnamese)")
    report.require("Harness Architecture" in pd, "PROJECT-detail: harness architecture")

    # ---- 9. Domain-specific content depth ----
    core = read(root / "skills" / "sub-core-analysis.md")
    report.require("binaural" in core.lower(), "core-analysis: binaural beats")
    report.require("isochronic" in core.lower(), "core-analysis: isochronic tones")
    report.require("Solfeggio" in core, "core-analysis: Solfeggio mention")
    report.require("Cochrane" in core, "core-analysis: Cochrane reference")
    report.require("contraindication" in core.lower(), "core-analysis: contraindications")
    report.require("HRV" in core, "core-analysis: HRV outcome")
    report.require("BPM" in core, "core-analysis: BPM parameter")

    # ---- 10. Encoding sanity (no mojibake) ----
    for f in ["CLAUDE.md", "skills/main.md", "SECOND-KNOWLEDGE-BRAIN.md"]:
        raw = (root / f).read_bytes()
        report.require(raw[:3] != b"\xef\xbb\xbf", f"encoding: {f} no BOM")
        try:
            raw.decode("utf-8")
            report.ok()
        except UnicodeDecodeError:
            report.fail(f"encoding: {f} valid UTF-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run structural & content tests for Skill 169.")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    report = TestReport()
    run_checks(report)
    total = report.total
    print(f"[run_test_scenarios] {report.passed}/{total} checks passed")
    if report.failures:
        for f in report.failures:
            print(f"  - FAIL: {f}")
        return 1
    print("[OK] all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())