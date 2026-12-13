"""
werr.lean_registry: Canonical Machine-Readable Lean 4 Science Bridge & Theorem Registry.

Connects WERR runtime gates, formal bridge proofs (WerrScienceBridge.lean), and multi-discipline
scientific theorem libraries (Geometry/PDE, DeepMind PaperLib, OperatorPhoenix, Physics, Number Theory,
Analysis, Differential Geometry, Mathlib4) with zero-sorry verification guarantees.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

_REGISTRY_PATH = Path(__file__).resolve().parent / "data" / "lean4_theorem_registry.json"


def load_lean_registry() -> Dict[str, Any]:
    """Load the canonical zero-sorry Lean 4 Science Bridge theorem registry."""
    return json.loads(_REGISTRY_PATH.read_text(encoding="utf-8"))


def list_verified_suites(domain: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return summary metadata for every verified Dagli Lab Lean 4 formalization suite."""
    reg = load_lean_registry()
    dom = domain.strip().lower() if domain else None
    out: List[Dict[str, Any]] = []
    for s in reg.get("suites", []):
        if dom and str(s.get("domain", "")).lower() != dom:
            continue
        out.append({
            "id": s["id"],
            "title": s["title"],
            "domain": s.get("domain", "mathematics"),
            "repo": s["repo"],
            "doi": s["doi"],
            "arxiv": s["arxiv"],
            "files_count": s["files_count"],
            "theorems_count": s["theorems_count"],
            "zero_sorry": len(s.get("real_sorry_files", [])) == 0,
        })
    return out


def get_suite(suite_id: str) -> Optional[Dict[str, Any]]:
    """Fetch a verified Lean 4 suite entry (original or external reference) by its canonical ID."""
    reg = load_lean_registry()
    for s in reg.get("suites", []) + reg.get("external_reference_suites", []):
        if s.get("id") == suite_id:
            return s
    return None


def list_domains() -> List[Dict[str, Any]]:
    """Return all scientific domains represented across original and indexed external Lean 4 suites."""
    reg = load_lean_registry()
    counts: Dict[str, Dict[str, int]] = {}
    for source, key in (("original", "suites"), ("external", "external_reference_suites")):
        for s in reg.get(key, []):
            dom = str(s.get("domain", "mathematics"))
            entry = counts.setdefault(dom, {"original_suites": 0, "external_suites": 0, "theorems": 0})
            if source == "original":
                entry["original_suites"] += 1
            else:
                entry["external_suites"] += 1
            entry["theorems"] += int(s.get("theorems_count", 0))
    return [{"domain": d, **v} for d, v in sorted(counts.items())]


def list_science_catalog(domain: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return preserved multi-discipline upstream Lean 4 repositories (indexed & on-demand)."""
    reg = load_lean_registry()
    dom = domain.strip().lower() if domain else None
    items = reg.get("science_discipline_catalog", [])
    if not dom:
        return list(items)
    return [c for c in items if dom in str(c.get("domain", "")).lower() or dom in str(c.get("discipline", "")).lower()]


def get_bridge_links(domain: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return machine-checked WerrScienceBridge.lean <-> upstream Lean 4 theorem bridge mappings."""
    reg = load_lean_registry()
    dom = domain.strip().lower() if domain else None
    links = reg.get("bridge_links", [])
    if not dom:
        return list(links)
    return [b for b in links if dom in str(b.get("domain", "")).lower()]


def find_theorems(
    query: str,
    limit: int = 25,
    include_external: bool = True,
    domain: Optional[str] = None,
) -> List[Dict[str, str]]:
    """Search verified Lean 4 theorem/lemma names across all suites and optional domain filter."""
    q = query.strip().lower()
    if not q:
        return []
    dom = domain.strip().lower() if domain else None
    reg = load_lean_registry()
    hits: List[Dict[str, str]] = []
    pools = [("dagli-lab", reg.get("suites", []))]
    if include_external:
        pools.append(("external-reference", reg.get("external_reference_suites", [])))
    for source, suite_list in pools:
        for s in suite_list:
            s_dom = str(s.get("domain", "mathematics")).lower()
            if dom and dom not in s_dom:
                continue
            for thm in s.get("all_theorems", []):
                if q in thm.lower():
                    hits.append({
                        "suite_id": s["id"],
                        "domain": s_dom,
                        "theorem": thm,
                        "repo": s["repo"],
                        "doi": s.get("doi", ""),
                        "source": source,
                    })
                    if len(hits) >= limit:
                        return hits
    return hits


def resolve_theorem_certificate(theorem_name: str) -> Optional[Dict[str, Any]]:
    """Resolve an exact theorem name to its full verification certificate and bridge links."""
    target = theorem_name.strip()
    if not target:
        return None
    reg = load_lean_registry()
    for source, key in (("dagli-lab", "suites"), ("external-reference", "external_reference_suites")):
        for s in reg.get(key, []):
            if target in s.get("all_theorems", []):
                related_bridges = [
                    b for b in reg.get("bridge_links", [])
                    if target in b.get("werr_theorems", []) or target in b.get("upstream_theorems", [])
                ]
                return {
                    "theorem": target,
                    "suite_id": s["id"],
                    "title": s["title"],
                    "domain": s.get("domain", "mathematics"),
                    "source": source,
                    "repo": s["repo"],
                    "doi": s.get("doi", ""),
                    "license": s.get("license", "BSL-1.1 / Open Science"),
                    "zero_sorry": len(s.get("real_sorry_files", [])) == 0,
                    "bridge_links": related_bridges,
                }
    return None


def verify_zero_sorry_corpus() -> Dict[str, Any]:
    """Verify that all registered original and indexed external suites report zero sorry holes."""
    reg = load_lean_registry()
    suites = reg.get("suites", [])
    ext_suites = reg.get("external_reference_suites", [])
    failing = [s["id"] for s in suites + ext_suites if s.get("real_sorry_files")]
    return {
        "schema": reg.get("schema", "werr.lean4_science_bridge.v3"),
        "zero_sorry_verified": len(failing) == 0,
        "failing_suites": failing,
        "total_suites": len(suites),
        "total_files": sum(int(s.get("files_count", 0)) for s in suites),
        "total_verified_theorems": sum(int(s.get("theorems_count", 0)) for s in suites),
        "external_reference_suites": len(ext_suites),
        "external_reference_theorems": sum(int(s.get("theorems_count", 0)) for s in ext_suites),
        "total_searchable_theorems": sum(int(s.get("theorems_count", 0)) for s in suites + ext_suites),
        "bridge_links_count": len(reg.get("bridge_links", [])),
        "science_catalog_count": len(reg.get("science_discipline_catalog", [])),
    }


_REPO_DOMAIN_HINTS: Dict[str, List[str]] = {
    "lean-tr-law": ["formal-law-turkish", "formal-law-universal"],
    "gunes-dili": ["linguistics-morphology", "cross-domain-bridge"],
    "werrobotics": ["robotics-maritime-cybernetics", "cross-domain-bridge", "formal-verification-ai"],
    "werracle": ["formal-verification-ai", "cross-domain-bridge"],
    "hermes-werracle-guard": ["formal-verification-ai", "cross-domain-bridge"],
    "hermes-verifiable-math": ["combinatorics-number-theory", "number-theory", "complex-dynamics", "cross-domain-bridge"],
    "werr-lean-triage": ["formal-verification-ai", "cross-domain-bridge", "algebra-group-theory"],
    "gap-lean4-port": ["algebra-group-theory", "cross-domain-bridge"],
    "general-divisor-theorem": ["number-theory", "combinatorics-number-theory"],
    "werr-elliptic-sieve": ["number-theory", "combinatorics-number-theory"],
    "niemeier-a8-umbral-moonshine": ["algebra-geometry", "multi-domain-deepmind", "cross-domain-bridge"],
    "werredur": ["physics-horizon-pedagogy", "geometry-pde", "cross-domain-bridge"],
    "werrsoma": ["physics-horizon-pedagogy", "geometry-pde", "complex-dynamics"],
    "werr-pitch-tracker": ["acoustics-telemetry", "linguistics-morphology"],
    "fractal-neural-synthesis": ["complex-dynamics", "cross-domain-bridge", "formal-verification-ai"],
    "werr": ["complex-dynamics", "cross-domain-bridge", "formal-verification-ai", "combinatorics-number-theory"],
    "answerr": ["formal-verification-ai", "complex-dynamics", "cross-domain-bridge"],
    "aegissat": ["robotics-maritime-cybernetics", "geometry-pde", "cross-domain-bridge"],
    "jumper-werr-reflex": ["robotics-maritime-cybernetics", "complex-dynamics", "formal-verification-ai"],
}


def recommend_theorems_for_task(
    task_text: str,
    repo_name: Optional[str] = None,
    limit: int = 15,
    include_external: bool = True,
) -> List[Dict[str, Any]]:
    """Recommend the highest-relevance verified 0-sorry Lean 4 theorems for a repo or task description."""
    tokens = [t for t in task_text.lower().replace("-", " ").replace("_", " ").split() if len(t) >= 2]
    preferred_domains: List[str] = []
    if repo_name:
        preferred_domains = _REPO_DOMAIN_HINTS.get(repo_name.strip().lower(), [])

    reg = load_lean_registry()
    pools = [("dagli-lab", reg.get("suites", []))]
    if include_external:
        pools.append(("external-reference", reg.get("external_reference_suites", [])))

    scored: List[tuple[int, Dict[str, Any]]] = []
    for source, suite_list in pools:
        for s in suite_list:
            s_dom = str(s.get("domain", "mathematics")).lower()
            s_id = str(s.get("id", "")).lower()
            s_title = str(s.get("title", "")).lower()
            dom_bonus = 4 if s_dom in preferred_domains else 0
            orig_bonus = 1 if source == "dagli-lab" else 0
            suite_meta_hits = sum(1 for tok in tokens if tok in s_id or tok in s_dom or tok in s_title)

            for thm in s.get("all_theorems", []):
                tl = thm.lower()
                thm_hits = sum(3 for tok in tokens if tok in tl)
                score = thm_hits + suite_meta_hits + dom_bonus + orig_bonus
                if thm_hits > 0 or (dom_bonus > 0 and suite_meta_hits > 0):
                    scored.append((
                        score,
                        {
                            "score": score,
                            "suite_id": s["id"],
                            "domain": s_dom,
                            "theorem": thm,
                            "source": source,
                            "repo": s["repo"],
                            "doi": s.get("doi", ""),
                        },
                    ))

    scored.sort(key=lambda pair: (-pair[0], pair[1]["source"] != "dagli-lab", pair[1]["theorem"]))
    return [item for _, item in scored[:limit]]
