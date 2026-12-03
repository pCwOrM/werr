"""
werr.lean_registry: Canonical Machine-Readable Registry of All 10 Zero-Sorry Lean 4 Suites.

Connects WERR runtime gates and software components to the verified Lean 4 theorem corpus
(764 kernel-checked theorems/lemmas across 63 files, 0 real sorry).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

_REGISTRY_PATH = Path(__file__).resolve().parent / "data" / "lean4_theorem_registry.json"


def load_lean_registry() -> Dict[str, Any]:
    """Load the canonical 10-suite zero-sorry Lean 4 theorem registry."""
    return json.loads(_REGISTRY_PATH.read_text(encoding="utf-8"))


def list_verified_suites() -> List[Dict[str, Any]]:
    """Return summary metadata for every verified Lean 4 formalization suite."""
    reg = load_lean_registry()
    return [
        {
            "id": s["id"],
            "title": s["title"],
            "repo": s["repo"],
            "doi": s["doi"],
            "arxiv": s["arxiv"],
            "files_count": s["files_count"],
            "theorems_count": s["theorems_count"],
            "zero_sorry": len(s.get("real_sorry_files", [])) == 0,
        }
        for s in reg.get("suites", [])
    ]


def get_suite(suite_id: str) -> Optional[Dict[str, Any]]:
    """Fetch a verified Lean 4 suite entry by its canonical ID."""
    reg = load_lean_registry()
    for s in reg.get("suites", []):
        if s.get("id") == suite_id:
            return s
    return None


def find_theorems(query: str, limit: int = 25) -> List[Dict[str, str]]:
    """Search verified Lean 4 theorem/lemma names across all 10 suites."""
    q = query.strip().lower()
    if not q:
        return []
    reg = load_lean_registry()
    hits: List[Dict[str, str]] = []
    for s in reg.get("suites", []):
        for thm in s.get("all_theorems", []):
            if q in thm.lower():
                hits.append({
                    "suite_id": s["id"],
                    "theorem": thm,
                    "repo": s["repo"],
                    "doi": s["doi"],
                })
                if len(hits) >= limit:
                    return hits
    return hits


def verify_zero_sorry_corpus() -> Dict[str, Any]:
    """Verify that all registered suites report zero unproven sorry holes."""
    reg = load_lean_registry()
    suites = reg.get("suites", [])
    failing = [s["id"] for s in suites if s.get("real_sorry_files")]
    return {
        "total_suites": len(suites),
        "total_files": reg.get("total_files", 0),
        "total_verified_theorems": reg.get("total_verified_theorems", 0),
        "zero_sorry_verified": (len(failing) == 0) and bool(reg.get("zero_sorry_verified")),
        "failing_suites": failing,
    }
