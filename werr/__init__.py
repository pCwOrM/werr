"""
werr: Constant-Storage (24-Byte) Fractal System-One Decision Engine (Waves & Errors)
Open-source machine-native intuitive decision framework for software.
Synchronized with GAP-0331 Z/nZ Constructive Modular Arithmetic & Lean 4 Science Bridge.
"""

from werr.datatypes import (
    NoulQuestion,
    ChoiceQuestion,
    ScoreQuestion,
    NoulAnswer,
    ChoiceAnswer,
    ScoreAnswer,
    WerrResponse,
    WevvResponse,
)
from werr.engine import WerrEngine, WevvEngine
from werr.calibration import DynamicCalibration
from werr.presets import (
    create_security_guard,
    create_smart_router,
    create_risk_evaluator,
    create_fast_reflex,
    create_bioneural_reflex,
)
from werr.router import AutoSeedRouter
from werr.gates import (
    DomainGate,
    DOMAIN_GATES,
    APISecurityGate,
    FinancialRiskGate,
    IoTSafetyGate,
    EcommerceFraudGate,
    GameCombatGate,
)

from werr.adapters import JevWireAdapter

from werr.modular_algebra import (
    constructive_extended_gcd,
    constructive_inverse_mod,
    is_unit_mod9,
    is_resonant_subideal_i3,
    neutralize_modular_perturbation,
    verify_gap0331_invariants,
)
from werr.lean_registry import (
    load_lean_registry,
    list_verified_suites,
    get_suite,
    list_domains,
    list_science_catalog,
    get_bridge_links,
    find_theorems,
    resolve_theorem_certificate,
    recommend_theorems_for_task,
    verify_zero_sorry_corpus,
)
from werr.spectral_guards import (
    RENEWAL_EXACT_CONSTANT,
    closed_form_renewal_upper_bound,
    cyclic_anti_hyperuniformity_fano,
    build_autocorr_from_ruler,
    algebraic_parity_norm_guard,
    verify_farkas_dual_certificate,
)

__version__ = "0.5.2"
__all__ = [
    "WerrEngine",
    "WevvEngine",
    "JevWireAdapter",
    "DynamicCalibration",
    "AutoSeedRouter",
    "DomainGate",
    "DOMAIN_GATES",
    "APISecurityGate",
    "FinancialRiskGate",
    "IoTSafetyGate",
    "EcommerceFraudGate",
    "GameCombatGate",
    "NoulQuestion",
    "ChoiceQuestion",
    "ScoreQuestion",
    "NoulAnswer",
    "ChoiceAnswer",
    "ScoreAnswer",
    "WerrResponse",
    "WevvResponse",
    "create_security_guard",
    "create_smart_router",
    "create_risk_evaluator",
    "create_fast_reflex",
    "create_bioneural_reflex",
    # GAP-0331 Constructive Modular Invariants
    "constructive_extended_gcd",
    "constructive_inverse_mod",
    "is_unit_mod9",
    "is_resonant_subideal_i3",
    "neutralize_modular_perturbation",
    "verify_gap0331_invariants",
    # Canonical 17-Suite Zero-Sorry Lean 4 Science & Law Bridge Registry (1,642 Original / 3,295 Searchable)
    "load_lean_registry",
    "list_verified_suites",
    "get_suite",
    "list_domains",
    "list_science_catalog",
    "get_bridge_links",
    "find_theorems",
    "resolve_theorem_certificate",
    "recommend_theorems_for_task",
    "verify_zero_sorry_corpus",
    # Papers 23-24 Zero-Dependency Spectral, Parity & Farkas Dual Guards
    "RENEWAL_EXACT_CONSTANT",
    "closed_form_renewal_upper_bound",
    "cyclic_anti_hyperuniformity_fano",
    "build_autocorr_from_ruler",
    "algebraic_parity_norm_guard",
    "verify_farkas_dual_certificate",
]
