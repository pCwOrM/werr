import unittest
from werr import (
    find_theorems,
    get_bridge_links,
    get_suite,
    list_domains,
    list_science_catalog,
    list_verified_suites,
    recommend_theorems_for_task,
    resolve_theorem_certificate,
    verify_zero_sorry_corpus,
)


class TestLeanRegistry(unittest.TestCase):
    def test_zero_sorry_corpus_completeness(self) -> None:
        summary = verify_zero_sorry_corpus()
        self.assertTrue(summary["zero_sorry_verified"])
        self.assertEqual(summary["failing_suites"], [])
        self.assertGreaterEqual(summary["total_suites"], 17)
        self.assertGreaterEqual(summary["total_verified_theorems"], 1642)
        self.assertGreaterEqual(summary["external_reference_theorems"], 1653)
        self.assertGreaterEqual(summary["total_searchable_theorems"], 3295)
        self.assertGreaterEqual(summary["bridge_links_count"], 6)
        self.assertGreaterEqual(summary["science_catalog_count"], 11)

    def test_suites_and_lookup(self) -> None:
        suites = list_verified_suites()
        ids = {s["id"] for s in suites}
        for expected in (
            "general-divisor-theorem",
            "gap-lean4-phase3",
            "erdos30-sidon-renewal",
            "erdos30-sidon-galois-lasserre",
            "erdos30-sidon-waves-42-46",
            "single-seed-procedural-xor",
            "holomorphic-collatz",
            "werracle-fixedpoint",
            "niemeier-a8-moonshine",
            "gunes-dili",
            "werr-pitch-tracker",
            "werr-science-bridge",
            "lean-tr-law",
            "werrobotics-maritime-helm",
        ):
            self.assertIn(expected, ids)
        gdt = get_suite("general-divisor-theorem")
        self.assertIsNotNone(gdt)
        self.assertIn("density_rate_error_bound", gdt["all_theorems"])
        hits = find_theorems("general_divisor_theorem")
        self.assertGreaterEqual(len(hits), 1)

    def test_science_bridge_domains_and_certificates(self) -> None:
        domains = {d["domain"] for d in list_domains()}
        self.assertIn("geometry-pde", domains)
        self.assertIn("multi-domain-deepmind", domains)
        self.assertIn("cross-domain-bridge", domains)

        geom_hits = find_theorems("energy_bounded", domain="geometry-pde")
        self.assertGreaterEqual(len(geom_hits), 1)

        dm_hits = find_theorems("quadraticMap", domain="multi-domain-deepmind")
        self.assertGreaterEqual(len(dm_hits), 1)

        cert = resolve_theorem_certificate("gNormSq_mul")
        self.assertIsNotNone(cert)
        self.assertEqual(cert["suite_id"], "werr-science-bridge")
        self.assertTrue(cert["zero_sorry"])
        self.assertGreaterEqual(len(cert["bridge_links"]), 1)

        bridges = get_bridge_links("geometry-pde")
        self.assertEqual(len(bridges), 1)
        self.assertEqual(bridges[0]["upstream_suite"], "lean-geometry-pde")

        catalog = list_science_catalog("physics")
        self.assertTrue(any(c["id"] == "physlean-heplean" for c in catalog))

        law_hits = find_theorems("hierarchy_prevailing_consistent", domain="formal-law-turkish")
        self.assertGreaterEqual(len(law_hits), 1)
        law_cert = resolve_theorem_certificate("tck_m31_consistent")
        self.assertIsNotNone(law_cert)
        self.assertEqual(law_cert["suite_id"], "lean-tr-law")
        self.assertTrue(law_cert["zero_sorry"])
        law_bridges = get_bridge_links("formal-law")
        self.assertEqual(len(law_bridges), 1)
        self.assertEqual(law_bridges[0]["upstream_suite"], "lexifina-lean-us-law-logic")

        recs = recommend_theorems_for_task("maritime spoofing rudder q16", repo_name="WERRobotics", limit=5)
        self.assertGreaterEqual(len(recs), 1)
        self.assertTrue(any(r["suite_id"] == "werrobotics-maritime-helm" for r in recs))

        er_recs = recommend_theorems_for_task("cyclic uncertainty spectral idempotency sidon", limit=5)
        self.assertGreaterEqual(len(er_recs), 1)
        self.assertTrue(any(r["suite_id"] == "erdos30-sidon-waves-42-46" for r in er_recs))


if __name__ == "__main__":
    unittest.main()
