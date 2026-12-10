import unittest
from werr import (
    find_theorems,
    get_suite,
    list_verified_suites,
    verify_zero_sorry_corpus,
)


class TestLeanRegistry(unittest.TestCase):
    def test_zero_sorry_corpus_completeness(self) -> None:
        summary = verify_zero_sorry_corpus()
        self.assertTrue(summary["zero_sorry_verified"])
        self.assertEqual(summary["failing_suites"], [])
        self.assertGreaterEqual(summary["total_suites"], 13)
        self.assertGreaterEqual(summary["total_verified_theorems"], 986)

    def test_suites_and_lookup(self) -> None:
        suites = list_verified_suites()
        ids = {s["id"] for s in suites}
        for expected in (
            "general-divisor-theorem",
            "gap-lean4-phase3",
            "erdos30-sidon-renewal",
            "erdos30-sidon-galois-lasserre",
            "single-seed-procedural-xor",
            "holomorphic-collatz",
            "werracle-fixedpoint",
            "niemeier-a8-moonshine",
            "gunes-dili",
            "werr-pitch-tracker",
        ):
            self.assertIn(expected, ids)
        gdt = get_suite("general-divisor-theorem")
        self.assertIsNotNone(gdt)
        self.assertIn("density_rate_error_bound", gdt["all_theorems"])
        hits = find_theorems("general_divisor_theorem")
        self.assertGreaterEqual(len(hits), 1)


if __name__ == "__main__":
    unittest.main()
