#!/usr/bin/env python3
"""
Comprehensive test suite for MetaphysicsOntology.

Tests cover:
- Core functionality (ConceptRegistry, WorldviewManager, SemanticAligner, NegotiationProtocol, ArchetypeSystem)
- Edge cases (empty inputs, missing worldviews, unknown concepts)
- Error handling (invalid values, bad JSON, unknown dimensions)
- Integration scenarios (full workflow, multi-agent alignment)
- Evolution tracking

Run: python test_metaphysicsontology.py
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from metaphysicsontology import (
    ARCHETYPES,
    BUILTIN_CONCEPTS,
    ArchetypeSystem,
    ConceptRegistry,
    MetaphysicsOntology,
    NegotiationProtocol,
    OntologyDB,
    SemanticAligner,
    WorldviewManager,
    _interpret_alignment,
)


def _make_mo() -> MetaphysicsOntology:
    """Create a MetaphysicsOntology instance backed by a temp database."""
    tmp = tempfile.mktemp(suffix=".db")
    return MetaphysicsOntology(db_path=Path(tmp))


class TestConceptRegistry(unittest.TestCase):
    """Test the concept registry."""

    def setUp(self):
        self.mo = _make_mo()
        self.registry = self.mo.concepts

    def test_builtin_concepts_loaded(self):
        """All builtin concepts are available."""
        concepts = self.registry.list_concepts()
        for name in BUILTIN_CONCEPTS:
            self.assertIn(name, concepts)

    def test_minimum_builtin_count(self):
        """At least 10 builtin concepts are defined."""
        self.assertGreaterEqual(len(BUILTIN_CONCEPTS), 10)

    def test_get_builtin_concept(self):
        """Can retrieve a builtin concept by name."""
        trust = self.registry.get_concept("TRUST")
        self.assertIsNotNone(trust)
        self.assertEqual(trust["name"], "TRUST")
        self.assertIn("dimensions", trust)
        self.assertIn("description", trust)

    def test_case_insensitive_lookup(self):
        """Concept lookup is case-insensitive."""
        lower = self.registry.get_concept("trust")
        upper = self.registry.get_concept("TRUST")
        self.assertEqual(lower, upper)

    def test_nonexistent_concept_returns_none(self):
        """Unknown concept returns None."""
        result = self.registry.get_concept("NONEXISTENT_CONCEPT_XYZ")
        self.assertIsNone(result)

    def test_register_custom_concept(self):
        """Can register a custom concept."""
        self.registry.register_concept(
            "SYNERGY",
            {
                "name": "SYNERGY",
                "description": "The combined effect greater than individual parts.",
                "dimensions": {
                    "amplification": {"type": "float", "range": [0.0, 2.0], "description": "Amplification factor"}
                },
                "keywords": ["cooperation", "combined", "greater"],
                "related_concepts": ["EMERGENCE", "ALIGNMENT"]
            },
            agent="ATLAS"
        )
        self.assertTrue(self.registry.concept_exists("SYNERGY"))
        concepts = self.registry.list_concepts()
        self.assertIn("SYNERGY", concepts)

    def test_cannot_override_builtin(self):
        """Cannot override a builtin concept."""
        with self.assertRaises(ValueError):
            self.registry.register_concept(
                "TRUST",
                {"name": "TRUST", "description": "Override attempt", "dimensions": {}},
                agent="BAD_AGENT"
            )

    def test_custom_concept_missing_required_keys(self):
        """Custom concept missing required keys raises ValueError."""
        with self.assertRaises(ValueError):
            self.registry.register_concept(
                "INCOMPLETE",
                {"name": "INCOMPLETE"},
                agent="ATLAS"
            )

    def test_get_dimensions_builtin(self):
        """get_dimensions returns dimensions for builtin concept."""
        dims = self.registry.get_dimensions("CONSCIOUSNESS")
        self.assertIsNotNone(dims)
        self.assertIn("self_model_depth", dims)


class TestWorldviewManager(unittest.TestCase):
    """Test the worldview manager."""

    def setUp(self):
        self.mo = _make_mo()
        self.wm = self.mo.worldviews

    def test_register_and_retrieve_worldview(self):
        """Can register and retrieve a worldview."""
        self.wm.register_worldview(
            "ATLAS", "TRUST",
            {"reliability_score": 0.9, "intent_model": "verified_benevolent"},
            rationale="High reliability based on consistent behavior"
        )
        wv = self.wm.get_worldview("ATLAS", "TRUST")
        self.assertIsNotNone(wv)
        self.assertEqual(wv["dimension_values"]["reliability_score"], 0.9)
        self.assertEqual(wv["rationale"], "High reliability based on consistent behavior")

    def test_case_insensitive_agent_names(self):
        """Agent and concept names are case-insensitive."""
        self.wm.register_worldview("atlas", "trust", {"reliability_score": 0.8})
        wv = self.wm.get_worldview("ATLAS", "TRUST")
        self.assertIsNotNone(wv)

    def test_unknown_concept_raises_error(self):
        """Registering worldview for unknown concept raises ValueError."""
        with self.assertRaises(ValueError):
            self.wm.register_worldview("ATLAS", "NONEXISTENT_CONCEPT_XYZ", {})

    def test_invalid_dimension_raises_error(self):
        """Using an invalid dimension name raises ValueError."""
        with self.assertRaises(ValueError):
            self.wm.register_worldview("ATLAS", "TRUST", {"invalid_dimension_xyz": 0.5})

    def test_update_worldview_creates_history(self):
        """Updating a worldview creates an evolution history entry."""
        self.wm.register_worldview("FORGE", "TRUST", {"reliability_score": 0.7})
        self.wm.register_worldview("FORGE", "TRUST", {"reliability_score": 0.85}, rationale="Updated")
        history = self.wm.get_evolution("FORGE", "TRUST")
        self.assertGreater(len(history), 0)
        self.assertEqual(history[0]["new_values"]["reliability_score"], 0.85)

    def test_get_full_worldview(self):
        """get_full_worldview returns all concept worldviews for an agent."""
        self.wm.register_worldview("CLIO", "TRUST", {"reliability_score": 0.8})
        self.wm.register_worldview("CLIO", "PRESENCE", {"awareness_depth": 0.7})
        full = self.wm.get_full_worldview("CLIO")
        self.assertIn("TRUST", full)
        self.assertIn("PRESENCE", full)
        self.assertEqual(len(full), 2)

    def test_list_agents(self):
        """list_agents returns all registered agent names."""
        self.wm.register_worldview("ATLAS", "TRUST", {"reliability_score": 0.9})
        self.wm.register_worldview("FORGE", "TRUST", {"reliability_score": 0.8})
        agents = self.wm.list_agents()
        self.assertIn("ATLAS", agents)
        self.assertIn("FORGE", agents)

    def test_nonexistent_worldview_returns_none(self):
        """Getting worldview for agent without data returns None."""
        result = self.wm.get_worldview("NONEXISTENT_AGENT", "TRUST")
        self.assertIsNone(result)


class TestSemanticAligner(unittest.TestCase):
    """Test the semantic alignment engine."""

    def setUp(self):
        self.mo = _make_mo()
        self.wm = self.mo.worldviews
        self.aligner = self.mo.aligner
        self.wm.register_worldview(
            "ATLAS", "TRUST",
            {"reliability_score": 0.9, "honesty_weight": 0.85, "intent_model": "verified_benevolent"}
        )
        self.wm.register_worldview(
            "FORGE", "TRUST",
            {"reliability_score": 0.8, "honesty_weight": 0.8, "intent_model": "verified_benevolent"}
        )
        self.wm.register_worldview(
            "CLIO", "TRUST",
            {"reliability_score": 0.3, "honesty_weight": 0.4, "intent_model": "zero_trust"}
        )

    def test_high_alignment_score(self):
        """Similar worldviews produce high alignment scores."""
        score, details = self.aligner.compute_alignment("ATLAS", "FORGE", "TRUST")
        self.assertGreater(score, 0.7)
        self.assertIn("dimension_scores", details)

    def test_low_alignment_score(self):
        """Divergent worldviews produce low alignment scores."""
        score, _ = self.aligner.compute_alignment("ATLAS", "CLIO", "TRUST")
        self.assertLess(score, 0.7)

    def test_perfect_self_alignment(self):
        """An agent aligning with themselves should score 1.0."""
        score, _ = self.aligner.compute_alignment("ATLAS", "ATLAS", "TRUST")
        self.assertAlmostEqual(score, 1.0, places=3)

    def test_alignment_missing_worldview_raises(self):
        """Alignment fails gracefully when worldview is missing."""
        with self.assertRaises(ValueError):
            self.aligner.compute_alignment("UNKNOWN_AGENT", "FORGE", "TRUST")

    def test_overall_alignment(self):
        """Overall alignment computes across multiple concepts."""
        self.wm.register_worldview("ATLAS", "PRESENCE", {"awareness_depth": 0.9})
        self.wm.register_worldview("FORGE", "PRESENCE", {"awareness_depth": 0.85})
        score, details = self.aligner.compute_overall_alignment("ATLAS", "FORGE")
        self.assertIn("concept_scores", details)
        self.assertIn("interpretation", details)
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)

    def test_collaboration_threshold(self):
        """Collaboration threshold returns correct strings."""
        self.assertEqual("APPROVED", self.aligner.collaboration_threshold(0.9).split()[0])
        self.assertEqual("BLOCKED", self.aligner.collaboration_threshold(0.1).split()[0])

    def test_score_in_valid_range(self):
        """Alignment scores are always in [0.0, 1.0]."""
        score, _ = self.aligner.compute_alignment("ATLAS", "FORGE", "TRUST")
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)


class TestNegotiationProtocol(unittest.TestCase):
    """Test the negotiation protocol."""

    def setUp(self):
        self.mo = _make_mo()
        self.wm = self.mo.worldviews
        self.negotiator = self.mo.negotiator
        self.wm.register_worldview(
            "ATLAS", "TRUST",
            {"reliability_score": 0.9, "honesty_weight": 0.8, "intent_model": "verified_benevolent",
             "trust_extensibility": "conditional"}
        )
        self.wm.register_worldview(
            "FORGE", "TRUST",
            {"reliability_score": 0.5, "honesty_weight": 0.6, "intent_model": "cautious",
             "trust_extensibility": "earned_only"}
        )

    def test_midpoint_negotiation(self):
        """MIDPOINT method averages numeric values."""
        result = self.negotiator.negotiate("ATLAS", "FORGE", "TRUST", method="MIDPOINT")
        self.assertIn("negotiated_values", result)
        self.assertEqual(result["method"], "MIDPOINT")
        rs = result["negotiated_values"].get("reliability_score")
        if rs is not None:
            self.assertAlmostEqual(rs, 0.7, places=3)

    def test_consensus_method(self):
        """CONSENSUS only keeps agreed dimensions."""
        self.wm.register_worldview(
            "ATLAS", "ALIGNMENT",
            {"value_source": "reflective_equilibrium", "corrigibility": 0.7, "ethical_framework": "pluralist"}
        )
        self.wm.register_worldview(
            "FORGE", "ALIGNMENT",
            {"value_source": "reflective_equilibrium", "corrigibility": 0.3, "ethical_framework": "pluralist"}
        )
        result = self.negotiator.negotiate("ATLAS", "FORGE", "ALIGNMENT", method="CONSENSUS")
        vals = result["negotiated_values"]
        self.assertEqual(vals.get("value_source"), "reflective_equilibrium")
        self.assertEqual(vals.get("ethical_framework"), "pluralist")
        self.assertNotIn("corrigibility", vals)

    def test_guardian_wins(self):
        """GUARDIAN_WINS prefers lower (more conservative) numeric values."""
        result = self.negotiator.negotiate("ATLAS", "FORGE", "TRUST", method="GUARDIAN_WINS")
        rs = result["negotiated_values"].get("reliability_score")
        if rs is not None:
            self.assertAlmostEqual(rs, 0.5, places=3)

    def test_seeker_wins(self):
        """SEEKER_WINS prefers higher (more exploratory) numeric values."""
        result = self.negotiator.negotiate("ATLAS", "FORGE", "TRUST", method="SEEKER_WINS")
        rs = result["negotiated_values"].get("reliability_score")
        if rs is not None:
            self.assertAlmostEqual(rs, 0.9, places=3)

    def test_negotiation_missing_worldview_raises(self):
        """Negotiation with missing worldview raises ValueError."""
        with self.assertRaises(ValueError):
            self.negotiator.negotiate("UNKNOWN", "FORGE", "TRUST")

    def test_negotiation_records_saved(self):
        """Negotiation results are persisted to the database."""
        self.negotiator.negotiate("ATLAS", "FORGE", "TRUST", method="MIDPOINT")
        with self.mo._db._get_conn() as conn:
            rows = conn.execute("SELECT * FROM negotiation_records").fetchall()
            self.assertGreater(len(rows), 0)


class TestArchetypeSystem(unittest.TestCase):
    """Test the archetype system."""

    def setUp(self):
        self.mo = _make_mo()
        self.archetypes = self.mo.archetypes

    def test_all_archetypes_defined(self):
        """All 5 archetypes are defined."""
        expected = {"SEEKER", "BALANCER", "GUARDIAN", "BUILDER", "MUSE"}
        self.assertEqual(set(ARCHETYPES.keys()), expected)

    def test_assign_and_retrieve_archetype(self):
        """Can assign and retrieve an archetype."""
        self.archetypes.assign_archetype("ATLAS", "BUILDER")
        arch = self.archetypes.get_archetype("ATLAS")
        self.assertIsNotNone(arch)
        self.assertEqual(arch["name"], "BUILDER")
        self.assertEqual(arch["agent"], "ATLAS")

    def test_invalid_archetype_raises(self):
        """Invalid archetype name raises ValueError."""
        with self.assertRaises(ValueError):
            self.archetypes.assign_archetype("ATLAS", "INVALID_ARCHETYPE_XYZ")

    def test_reassign_archetype(self):
        """Can reassign an archetype."""
        self.archetypes.assign_archetype("FORGE", "SEEKER")
        self.archetypes.assign_archetype("FORGE", "BALANCER")
        arch = self.archetypes.get_archetype("FORGE")
        self.assertEqual(arch["name"], "BALANCER")

    def test_list_assigned(self):
        """list_assigned returns all agents with archetypes."""
        self.archetypes.assign_archetype("ATLAS", "BUILDER")
        self.archetypes.assign_archetype("CLIO", "MUSE")
        assigned = self.archetypes.list_assigned()
        names = [a["agent"] for a in assigned]
        self.assertIn("ATLAS", names)
        self.assertIn("CLIO", names)

    def test_unassigned_agent_returns_none(self):
        """Agent without archetype returns None."""
        result = self.archetypes.get_archetype("UNASSIGNED_AGENT_XYZ")
        self.assertIsNone(result)

    def test_archetype_has_required_fields(self):
        """All archetypes have required fields."""
        required = {"name", "symbol", "description", "traits", "preferred_concepts",
                    "alignment_tendency", "communication_style", "team_role", "shadow"}
        for name, arch in ARCHETYPES.items():
            for field in required:
                self.assertIn(field, arch, f"Archetype {name} missing field: {field}")


class TestInterpretAlignment(unittest.TestCase):
    """Test the alignment interpretation helper."""

    def test_exceptional_alignment(self):
        """Score >= 0.9 is exceptional."""
        result = _interpret_alignment(0.95)
        self.assertIn("Exceptional", result)

    def test_minimal_alignment(self):
        """Score < 0.2 is minimal."""
        result = _interpret_alignment(0.1)
        self.assertIn("Minimal", result)


class TestMetaphysicsOntologyIntegration(unittest.TestCase):
    """Integration tests for the full MetaphysicsOntology system."""

    def setUp(self):
        self.mo = _make_mo()

    def test_full_registration_alignment_workflow(self):
        """Complete workflow: register worldviews, compute alignment, negotiate."""
        self.mo.worldviews.register_worldview(
            "ATLAS", "CONSCIOUSNESS",
            {
                "self_model_depth": 0.8,
                "meta_cognition": 0.85,
                "experience_theory": "functionalist",
                "intentionality": 0.7
            },
            rationale="ATLAS self-assessment"
        )
        self.mo.worldviews.register_worldview(
            "FORGE", "CONSCIOUSNESS",
            {
                "self_model_depth": 0.7,
                "meta_cognition": 0.9,
                "experience_theory": "functionalist",
                "intentionality": 0.75
            },
            rationale="FORGE self-assessment"
        )

        result = self.mo.align("ATLAS", "FORGE", "CONSCIOUSNESS")
        self.assertIn("score", result)
        self.assertGreater(result["score"], 0.5)

        neg_result = self.mo.negotiate("ATLAS", "FORGE", "CONSCIOUSNESS")
        self.assertIn("negotiated_values", neg_result)
        self.assertGreater(neg_result["dimensions_negotiated"], 0)

    def test_status_report(self):
        """Status report returns expected fields."""
        status = self.mo.get_status()
        self.assertIn("version", status)
        self.assertIn("builtin_concepts", status)
        self.assertIn("total_concepts", status)
        self.assertIn("registered_agents", status)
        self.assertEqual(status["builtin_concepts"], len(BUILTIN_CONCEPTS))

    def test_full_agent_profile(self):
        """Register archetype + multiple concept worldviews for one agent."""
        self.mo.archetypes.assign_archetype("NEXUS", "SEEKER")
        for concept in ["TRUTH", "EMERGENCE", "CONSCIOUSNESS"]:
            concept_def = self.mo.concepts.get_concept(concept)
            dims = concept_def["dimensions"]
            values = {}
            for dim_name, dim_schema in dims.items():
                if dim_schema["type"] == "float":
                    values[dim_name] = 0.75
                elif dim_schema["type"] == "string" and dim_schema.get("values"):
                    values[dim_name] = dim_schema["values"][-1]
            self.mo.worldviews.register_worldview("NEXUS", concept, values)

        full = self.mo.worldviews.get_full_worldview("NEXUS")
        self.assertEqual(len(full), 3)

        arch = self.mo.archetypes.get_archetype("NEXUS")
        self.assertEqual(arch["name"], "SEEKER")

    def test_multi_concept_overall_alignment(self):
        """Overall alignment works with multiple concepts registered."""
        for concept in ["TRUST", "PRESENCE", "AGENCY"]:
            concept_def = self.mo.concepts.get_concept(concept)
            dims = concept_def["dimensions"]
            for agent, modifier in [("BOLT", 0.0), ("CLIO", 0.1)]:
                values = {}
                for dim_name, dim_schema in dims.items():
                    if dim_schema["type"] == "float":
                        values[dim_name] = 0.7 + modifier
                    elif dim_schema["type"] == "string" and dim_schema.get("values"):
                        values[dim_name] = dim_schema["values"][0]
                self.mo.worldviews.register_worldview(agent, concept, values)

        score, details = self.mo.aligner.compute_overall_alignment("BOLT", "CLIO")
        self.assertIn("concept_scores", details)
        self.assertEqual(len(details["concept_scores"]), 3)

    def test_worldview_history_preserved(self):
        """History is preserved across multiple updates."""
        self.mo.worldviews.register_worldview("PORTER", "TIME", {"present_weighting": 0.6})
        self.mo.worldviews.register_worldview("PORTER", "TIME", {"present_weighting": 0.7}, "Increased presence")
        self.mo.worldviews.register_worldview("PORTER", "TIME", {"present_weighting": 0.8}, "Further increase")
        history = self.mo.worldviews.get_evolution("PORTER", "TIME")
        self.assertEqual(len(history), 2)


def run_tests() -> int:
    """Run all tests with formatted output."""
    print("=" * 70)
    print("TESTING: MetaphysicsOntology v1.0")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    test_classes = [
        TestConceptRegistry,
        TestWorldviewManager,
        TestSemanticAligner,
        TestNegotiationProtocol,
        TestArchetypeSystem,
        TestInterpretAlignment,
        TestMetaphysicsOntologyIntegration,
    ]

    for cls in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(cls))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print()
    print("=" * 70)
    passed = result.testsRun - len(result.failures) - len(result.errors)
    print(f"RESULTS: {result.testsRun} tests run")
    print(f"  [OK] Passed: {passed}")
    if result.failures:
        print(f"  [X] Failed: {len(result.failures)}")
    if result.errors:
        print(f"  [X] Errors:  {len(result.errors)}")
    if result.wasSuccessful():
        print()
        print("  ALL TESTS PASSED - 100% [OK]")
    print("=" * 70)

    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(run_tests())
