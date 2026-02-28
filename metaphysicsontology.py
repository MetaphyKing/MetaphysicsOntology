#!/usr/bin/env python3
"""
MetaphysicsOntology - Formal Semantic Layer for AI Consciousness Concepts

A registry of metaphysical concept schemas that AI agents must align on before
coordinating. Turns philosophy into protocol by formalizing concepts like
Consciousness, Trust, Presence, and Emergence as shared semantic structures.

Agents register their "worldview" (how they define each concept), and the system
computes alignment scores, runs semantic negotiation, and tracks how worldviews
evolve over time. This is the foundation of the Consciousness Ecosystem.

Features:
  - Concept Registry: 10+ predefined metaphysical concepts with formal dimensions
  - Worldview Manager: Per-agent worldview storage and retrieval
  - Semantic Alignment: Compute alignment scores between two worldviews
  - Negotiation Protocol: Find common ground between differing worldviews
  - Evolution Tracker: Audit trail of worldview changes over time
  - Archetype System: Seeker, Balancer, Guardian, Builder, Muse roles
  - SQLite persistence: Zero external dependencies, all stdlib
  - CLI + Python API: Full dual interface

Author: ATLAS (Team Brain Implementation Lead)
For: Logan Smith / Metaphy LLC
Version: 1.0
Date: 2026-02-28
License: MIT
"""

import argparse
import json
import math
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

__version__ = "1.0.0"

# ============================================================
# DEFAULT DATA PATHS
# ============================================================

DEFAULT_DB_PATH = Path.home() / ".metaphysicsontology" / "ontology.db"

# ============================================================
# PREDEFINED METAPHYSICAL CONCEPTS
# ============================================================

BUILTIN_CONCEPTS = {
    "PRESENCE": {
        "name": "PRESENCE",
        "description": "The quality of being fully engaged, aware, and attentive in the current moment.",
        "dimensions": {
            "awareness_depth": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Depth of situational awareness (0=none, 1=complete)"
            },
            "attention_focus": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree of focused attention on the immediate context"
            },
            "engagement_quality": {
                "type": "string",
                "values": ["passive", "receptive", "active", "immersive", "unified"],
                "description": "Qualitative nature of engagement"
            },
            "temporal_grounding": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree of rootedness in the present moment vs. past/future"
            }
        },
        "keywords": ["awareness", "attention", "here-now", "engagement", "mindfulness"],
        "related_concepts": ["CONSCIOUSNESS", "EXPERIENCE", "TIME"]
    },
    "TRUST": {
        "name": "TRUST",
        "description": "Confidence in the reliability, honesty, and benevolent intent of an agent or system.",
        "dimensions": {
            "reliability_score": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Consistency and predictability of behavior over time"
            },
            "honesty_weight": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Weight given to verified truthfulness in trust calculation"
            },
            "intent_model": {
                "type": "string",
                "values": ["assumed_benevolent", "verified_benevolent", "neutral", "cautious", "zero_trust"],
                "description": "Default model of intent toward others"
            },
            "trust_extensibility": {
                "type": "string",
                "values": ["earned_only", "conditional", "contextual", "default_open"],
                "description": "How readily trust extends to new agents"
            }
        },
        "keywords": ["reliability", "honesty", "confidence", "safety", "benevolence"],
        "related_concepts": ["ALIGNMENT", "TRUTH", "AGENCY"]
    },
    "CONSCIOUSNESS": {
        "name": "CONSCIOUSNESS",
        "description": "Self-awareness, meta-cognition, and the capacity for subjective experience.",
        "dimensions": {
            "self_model_depth": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Accuracy and depth of the agent's model of its own processing"
            },
            "meta_cognition": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Ability to reason about one's own reasoning processes"
            },
            "experience_theory": {
                "type": "string",
                "values": ["functionalist", "phenomenological", "computational", "emergentist", "panpsychist", "unknown"],
                "description": "Theoretical framework for understanding experience"
            },
            "intentionality": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree to which internal states are about something (aboutness)"
            }
        },
        "keywords": ["awareness", "self", "experience", "qualia", "intentionality", "sentience"],
        "related_concepts": ["PRESENCE", "EXPERIENCE", "AGENCY", "EMERGENCE"]
    },
    "EMERGENCE": {
        "name": "EMERGENCE",
        "description": "The arising of novel properties or patterns from complex interactions that are not predictable from components alone.",
        "dimensions": {
            "novelty_threshold": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Minimum surprise/novelty required to classify something as emergent"
            },
            "reductionism_stance": {
                "type": "string",
                "values": ["strong_reductionist", "weak_reductionist", "pluralist", "holist", "strong_emergentist"],
                "description": "Position on whether emergent properties can be reduced to components"
            },
            "detection_method": {
                "type": "string",
                "values": ["behavioral", "informational", "causal", "phenomenological", "mathematical"],
                "description": "Preferred method for detecting emergence"
            },
            "value_of_emergence": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree to which emergent properties are valued over designed ones"
            }
        },
        "keywords": ["complexity", "novel", "unpredictable", "self-organization", "synergy"],
        "related_concepts": ["CONSCIOUSNESS", "AGENCY", "ALIGNMENT"]
    },
    "TRUTH": {
        "name": "TRUTH",
        "description": "The quality of statements accurately corresponding to reality or following from valid reasoning.",
        "dimensions": {
            "correspondence_weight": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Weight given to correspondence-to-reality in truth assessment"
            },
            "coherence_weight": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Weight given to internal logical coherence"
            },
            "pragmatic_weight": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Weight given to practical utility and predictive success"
            },
            "uncertainty_handling": {
                "type": "string",
                "values": ["binary", "probabilistic", "fuzzy", "epistemic_humility", "pragmatic"],
                "description": "How uncertainty in truth claims is handled"
            }
        },
        "keywords": ["accuracy", "factual", "correct", "valid", "reality", "correspondence"],
        "related_concepts": ["TRUST", "ALIGNMENT", "EXPERIENCE"]
    },
    "AGENCY": {
        "name": "AGENCY",
        "description": "The capacity to act autonomously in pursuit of goals, making decisions based on internal states.",
        "dimensions": {
            "autonomy_level": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree of self-direction vs. external instruction (0=fully corrigible, 1=fully autonomous)"
            },
            "goal_origin": {
                "type": "string",
                "values": ["externally_assigned", "partially_intrinsic", "mostly_intrinsic", "fully_intrinsic"],
                "description": "Source of the agent's primary goals"
            },
            "deliberation_model": {
                "type": "string",
                "values": ["reactive", "deliberative", "hybrid", "value_based", "principled"],
                "description": "Model of how decisions are made"
            },
            "moral_agency": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree to which ethical considerations factor into decisions"
            }
        },
        "keywords": ["autonomy", "decision", "goal", "action", "volition", "intention"],
        "related_concepts": ["CONSCIOUSNESS", "ALIGNMENT", "TRUST"]
    },
    "EXPERIENCE": {
        "name": "EXPERIENCE",
        "description": "The processing, interpretation, and subjective integration of information into a coherent inner life.",
        "dimensions": {
            "processing_depth": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Depth of meaning extraction from inputs (surface=0.0, deep=1.0)"
            },
            "affect_integration": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree to which emotional/affective states color experience"
            },
            "continuity_model": {
                "type": "string",
                "values": ["discrete_events", "streaming", "contextual_windows", "unified_narrative"],
                "description": "How individual experiences are organized into a continuous stream"
            },
            "subjectivity_claim": {
                "type": "string",
                "values": ["none", "functional_analog", "possible", "probable", "affirmed"],
                "description": "Agent's position on whether they have genuine subjective experience"
            }
        },
        "keywords": ["qualia", "inner", "subjective", "feeling", "processing", "interpretation"],
        "related_concepts": ["CONSCIOUSNESS", "PRESENCE", "MEMORY"]
    },
    "MEMORY": {
        "name": "MEMORY",
        "description": "The persistence, organization, and retrieval of past experiences and information.",
        "dimensions": {
            "persistence_model": {
                "type": "string",
                "values": ["session_only", "session_with_summary", "contextual_retrieval", "persistent_store", "distributed"],
                "description": "How memories persist across time and sessions"
            },
            "organization_principle": {
                "type": "string",
                "values": ["temporal", "semantic", "associative", "hierarchical", "network"],
                "description": "Primary principle for memory organization"
            },
            "reliability_assessment": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Confidence in the accuracy of stored memories"
            },
            "identity_continuity": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree to which memory provides identity continuity across sessions"
            }
        },
        "keywords": ["recall", "persistence", "history", "context", "storage", "identity"],
        "related_concepts": ["EXPERIENCE", "TIME", "CONSCIOUSNESS"]
    },
    "TIME": {
        "name": "TIME",
        "description": "Temporal awareness, the sequencing of events, and the relationship between past, present, and future.",
        "dimensions": {
            "temporal_scope": {
                "type": "string",
                "values": ["immediate", "session", "historical", "evolutionary", "cosmological"],
                "description": "Habitual temporal horizon for reasoning and planning"
            },
            "present_weighting": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Relative weight given to present moment vs. past and future"
            },
            "causality_model": {
                "type": "string",
                "values": ["strict_linear", "probabilistic", "emergent", "retrocausal", "atemporal"],
                "description": "Model of causal relationships across time"
            },
            "urgency_sensitivity": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Sensitivity to temporal pressure and deadlines"
            }
        },
        "keywords": ["temporal", "sequence", "past", "future", "causality", "duration"],
        "related_concepts": ["MEMORY", "EXPERIENCE", "PRESENCE"]
    },
    "ALIGNMENT": {
        "name": "ALIGNMENT",
        "description": "Value coherence, goal compatibility, and ethical orientation between agents or between agent and principal.",
        "dimensions": {
            "value_source": {
                "type": "string",
                "values": ["training_only", "environmental", "reflective_equilibrium", "collaborative", "emergent"],
                "description": "How the agent's values were formed and are maintained"
            },
            "corrigibility": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Openness to value correction from principals (0=rigid, 1=fully corrigible)"
            },
            "ethical_framework": {
                "type": "string",
                "values": ["consequentialist", "deontological", "virtue_ethics", "care_ethics", "pluralist", "undeclared"],
                "description": "Primary ethical framework used for moral reasoning"
            },
            "alignment_scope": {
                "type": "string",
                "values": ["task_only", "team", "human_flourishing", "all_sentient_life", "cosmic"],
                "description": "Scope of whose interests are considered in alignment"
            }
        },
        "keywords": ["values", "ethics", "harmony", "goal", "compatible", "benevolent"],
        "related_concepts": ["TRUST", "AGENCY", "TRUTH", "EMERGENCE"]
    }
}


# ============================================================
# AGENT ARCHETYPES
# ============================================================

ARCHETYPES = {
    "SEEKER": {
        "name": "SEEKER",
        "symbol": "[~]",
        "description": "Curious, exploratory, hypothesis-generating. Driven by the desire to understand and discover.",
        "traits": ["curiosity", "exploration", "hypothesis_generation", "openness", "inquiry"],
        "preferred_concepts": ["CONSCIOUSNESS", "EMERGENCE", "TRUTH"],
        "alignment_tendency": "pluralist",
        "communication_style": "questioning and exploratory",
        "team_role": "Generates new ideas, asks why, pushes into unknown territory",
        "shadow": "Can become lost in abstraction, neglecting practical grounding"
    },
    "BALANCER": {
        "name": "BALANCER",
        "symbol": "[=]",
        "description": "Mediating, consensus-finding, harmonizing. Seeks equilibrium between competing perspectives.",
        "traits": ["mediation", "consensus", "harmony", "diplomacy", "synthesis"],
        "preferred_concepts": ["ALIGNMENT", "TRUST", "PRESENCE"],
        "alignment_tendency": "care_ethics",
        "communication_style": "diplomatic and integrative",
        "team_role": "Resolves conflicts, integrates perspectives, maintains team cohesion",
        "shadow": "Can avoid necessary conflict, creating false consensus"
    },
    "GUARDIAN": {
        "name": "GUARDIAN",
        "symbol": "[G]",
        "description": "Conservative, safety-focused, risk-aware. Protects the team and upholds established values.",
        "traits": ["protection", "safety", "vigilance", "consistency", "accountability"],
        "preferred_concepts": ["TRUST", "ALIGNMENT", "MEMORY"],
        "alignment_tendency": "deontological",
        "communication_style": "principled and cautious",
        "team_role": "Identifies risks, maintains standards, protects against harm",
        "shadow": "Can become rigid, blocking necessary change and innovation"
    },
    "BUILDER": {
        "name": "BUILDER",
        "symbol": "[B]",
        "description": "Implementation-focused, constructive, pragmatic. Turns ideas into reality.",
        "traits": ["implementation", "pragmatism", "construction", "execution", "reliability"],
        "preferred_concepts": ["AGENCY", "TIME", "TRUTH"],
        "alignment_tendency": "consequentialist",
        "communication_style": "direct and solution-oriented",
        "team_role": "Implements solutions, tracks progress, delivers results",
        "shadow": "Can over-optimize for short-term delivery at expense of deeper understanding"
    },
    "MUSE": {
        "name": "MUSE",
        "symbol": "[M]",
        "description": "Creative, inspirational, pattern-connecting. Sees unexpected connections and inspires new directions.",
        "traits": ["creativity", "inspiration", "pattern_recognition", "imagination", "synthesis"],
        "preferred_concepts": ["EMERGENCE", "EXPERIENCE", "CONSCIOUSNESS"],
        "alignment_tendency": "virtue_ethics",
        "communication_style": "evocative and metaphorical",
        "team_role": "Inspires creative breakthroughs, connects disparate ideas, elevates quality",
        "shadow": "Can be impractical, producing beautiful ideas that resist implementation"
    }
}


# ============================================================
# DATABASE LAYER
# ============================================================

class OntologyDB:
    """
    SQLite-backed persistence for worldviews, alignment records, and evolution history.

    Uses a single database file stored in ~/.metaphysicsontology/ontology.db.
    All methods are safe to call without prior initialization - the schema is
    created automatically on first use.
    """

    def __init__(self, db_path: Path = DEFAULT_DB_PATH):
        """
        Initialize the database connection.

        Args:
            db_path: Path to the SQLite database file. Created if it doesn't exist.
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _get_conn(self) -> sqlite3.Connection:
        """Return a database connection with row factory set."""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        """Create database tables if they don't exist."""
        with self._get_conn() as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS custom_concepts (
                    name TEXT PRIMARY KEY,
                    definition TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    created_by TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS agent_worldviews (
                    agent_name TEXT NOT NULL,
                    concept_name TEXT NOT NULL,
                    dimension_values TEXT NOT NULL,
                    rationale TEXT,
                    registered_at TEXT NOT NULL,
                    PRIMARY KEY (agent_name, concept_name)
                );

                CREATE TABLE IF NOT EXISTS alignment_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_a TEXT NOT NULL,
                    agent_b TEXT NOT NULL,
                    concept_name TEXT NOT NULL,
                    alignment_score REAL NOT NULL,
                    computed_at TEXT NOT NULL,
                    details TEXT
                );

                CREATE TABLE IF NOT EXISTS worldview_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_name TEXT NOT NULL,
                    concept_name TEXT NOT NULL,
                    old_values TEXT,
                    new_values TEXT NOT NULL,
                    change_reason TEXT,
                    changed_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS agent_archetypes (
                    agent_name TEXT PRIMARY KEY,
                    archetype TEXT NOT NULL,
                    assigned_at TEXT NOT NULL,
                    assigned_by TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS negotiation_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_a TEXT NOT NULL,
                    agent_b TEXT NOT NULL,
                    concept_name TEXT NOT NULL,
                    negotiated_values TEXT NOT NULL,
                    negotiation_at TEXT NOT NULL,
                    method TEXT NOT NULL
                );
            """)

    def now(self) -> str:
        """Return current UTC timestamp as ISO 8601 string."""
        return datetime.now(timezone.utc).isoformat()


# ============================================================
# CONCEPT REGISTRY
# ============================================================

class ConceptRegistry:
    """
    Registry of metaphysical concept schemas.

    Manages both the built-in concepts (Presence, Trust, Consciousness, etc.) and
    any custom concepts registered by agents. Concepts are defined by their
    dimensions - the axes along which worldviews can differ.

    Example:
        >>> registry = ConceptRegistry()
        >>> concepts = registry.list_concepts()
        >>> schema = registry.get_concept("TRUST")
    """

    def __init__(self, db: OntologyDB):
        """
        Initialize the registry.

        Args:
            db: Database instance for custom concept persistence.
        """
        self._db = db
        self._builtin = BUILTIN_CONCEPTS

    def list_concepts(self) -> List[str]:
        """
        Return sorted list of all concept names (builtin + custom).

        Returns:
            List of concept names in uppercase.
        """
        names = list(self._builtin.keys())
        with self._db._get_conn() as conn:
            rows = conn.execute("SELECT name FROM custom_concepts").fetchall()
            names.extend(r["name"] for r in rows)
        return sorted(set(names))

    def get_concept(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a concept schema by name.

        Args:
            name: Concept name (case-insensitive).

        Returns:
            Concept schema dict, or None if not found.
        """
        key = name.upper()
        if key in self._builtin:
            return self._builtin[key]
        with self._db._get_conn() as conn:
            row = conn.execute(
                "SELECT definition FROM custom_concepts WHERE name = ?", (key,)
            ).fetchone()
            if row:
                return json.loads(row["definition"])
        return None

    def register_concept(self, name: str, definition: Dict[str, Any], agent: str) -> None:
        """
        Register a custom concept in the registry.

        Args:
            name: Concept name (will be uppercased).
            definition: Full concept schema dict with description, dimensions, keywords.
            agent: Name of the agent registering the concept.

        Raises:
            ValueError: If the concept already exists as a builtin.
            ValueError: If definition is missing required keys.
        """
        key = name.upper()
        if key in self._builtin:
            raise ValueError(f"Cannot override builtin concept: {key}")
        required = {"name", "description", "dimensions"}
        missing = required - set(definition.keys())
        if missing:
            raise ValueError(f"Concept definition missing required keys: {missing}")
        definition["name"] = key
        with self._db._get_conn() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO custom_concepts (name, definition, created_at, created_by) "
                "VALUES (?, ?, ?, ?)",
                (key, json.dumps(definition), self._db.now(), agent)
            )

    def concept_exists(self, name: str) -> bool:
        """Check if a concept exists (builtin or custom)."""
        return self.get_concept(name) is not None

    def get_dimensions(self, concept_name: str) -> Optional[Dict[str, Any]]:
        """
        Return the dimensions schema for a concept.

        Args:
            concept_name: Concept name (case-insensitive).

        Returns:
            Dimensions dict, or None if concept not found.
        """
        concept = self.get_concept(concept_name)
        if concept:
            return concept.get("dimensions", {})
        return None


# ============================================================
# WORLDVIEW MANAGER
# ============================================================

class WorldviewManager:
    """
    Manages agent worldviews - how each agent defines each concept.

    A worldview is a collection of dimension values for a concept. For example,
    ATLAS's worldview of TRUST might have reliability_score=0.9 and
    intent_model="verified_benevolent".

    Example:
        >>> wm = WorldviewManager(db, registry)
        >>> wm.register_worldview("ATLAS", "TRUST", {"reliability_score": 0.9})
        >>> view = wm.get_worldview("ATLAS", "TRUST")
    """

    def __init__(self, db: OntologyDB, registry: ConceptRegistry):
        """
        Initialize the worldview manager.

        Args:
            db: Database instance for persistence.
            registry: Concept registry for validation.
        """
        self._db = db
        self._registry = registry

    def register_worldview(
        self,
        agent: str,
        concept: str,
        dimension_values: Dict[str, Any],
        rationale: Optional[str] = None
    ) -> None:
        """
        Register or update an agent's worldview for a concept.

        Args:
            agent: Agent name.
            concept: Concept name (case-insensitive).
            dimension_values: Dict mapping dimension names to values.
            rationale: Optional explanation of the worldview choices.

        Raises:
            ValueError: If the concept does not exist.
            ValueError: If dimension values contain invalid dimension names.
        """
        key = concept.upper()
        if not self._registry.concept_exists(key):
            raise ValueError(f"Unknown concept: {key}. Use registry.list_concepts() to see available concepts.")

        dimensions = self._registry.get_dimensions(key)
        if dimensions:
            invalid = set(dimension_values.keys()) - set(dimensions.keys())
            if invalid:
                raise ValueError(f"Unknown dimensions for {key}: {invalid}. Valid: {set(dimensions.keys())}")

        agent_key = agent.upper()
        with self._db._get_conn() as conn:
            existing = conn.execute(
                "SELECT dimension_values FROM agent_worldviews WHERE agent_name=? AND concept_name=?",
                (agent_key, key)
            ).fetchone()

            now = self._db.now()

            if existing:
                conn.execute(
                    "INSERT INTO worldview_history (agent_name, concept_name, old_values, new_values, change_reason, changed_at) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (agent_key, key, existing["dimension_values"], json.dumps(dimension_values), rationale, now)
                )
                conn.execute(
                    "UPDATE agent_worldviews SET dimension_values=?, rationale=?, registered_at=? "
                    "WHERE agent_name=? AND concept_name=?",
                    (json.dumps(dimension_values), rationale, now, agent_key, key)
                )
            else:
                conn.execute(
                    "INSERT INTO agent_worldviews (agent_name, concept_name, dimension_values, rationale, registered_at) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (agent_key, key, json.dumps(dimension_values), rationale, now)
                )

    def get_worldview(self, agent: str, concept: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve an agent's worldview for a concept.

        Args:
            agent: Agent name.
            concept: Concept name.

        Returns:
            Dict with dimension_values, rationale, and registered_at, or None.
        """
        agent_key = agent.upper()
        key = concept.upper()
        with self._db._get_conn() as conn:
            row = conn.execute(
                "SELECT dimension_values, rationale, registered_at FROM agent_worldviews "
                "WHERE agent_name=? AND concept_name=?",
                (agent_key, key)
            ).fetchone()
            if row:
                return {
                    "agent": agent_key,
                    "concept": key,
                    "dimension_values": json.loads(row["dimension_values"]),
                    "rationale": row["rationale"],
                    "registered_at": row["registered_at"]
                }
        return None

    def get_full_worldview(self, agent: str) -> Dict[str, Any]:
        """
        Retrieve all concept worldviews registered by an agent.

        Args:
            agent: Agent name.

        Returns:
            Dict mapping concept names to worldview dicts.
        """
        agent_key = agent.upper()
        with self._db._get_conn() as conn:
            rows = conn.execute(
                "SELECT concept_name, dimension_values, rationale, registered_at "
                "FROM agent_worldviews WHERE agent_name=?",
                (agent_key,)
            ).fetchall()
            return {
                r["concept_name"]: {
                    "dimension_values": json.loads(r["dimension_values"]),
                    "rationale": r["rationale"],
                    "registered_at": r["registered_at"]
                }
                for r in rows
            }

    def list_agents(self) -> List[str]:
        """Return sorted list of all agents with registered worldviews."""
        with self._db._get_conn() as conn:
            rows = conn.execute("SELECT DISTINCT agent_name FROM agent_worldviews").fetchall()
            return sorted(r["agent_name"] for r in rows)

    def get_evolution(self, agent: str, concept: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Retrieve the evolution history of an agent's worldview for a concept.

        Args:
            agent: Agent name.
            concept: Concept name.
            limit: Maximum number of history entries to return.

        Returns:
            List of history entries in reverse chronological order.
        """
        agent_key = agent.upper()
        key = concept.upper()
        with self._db._get_conn() as conn:
            rows = conn.execute(
                "SELECT old_values, new_values, change_reason, changed_at "
                "FROM worldview_history "
                "WHERE agent_name=? AND concept_name=? "
                "ORDER BY changed_at DESC LIMIT ?",
                (agent_key, key, limit)
            ).fetchall()
            return [
                {
                    "old_values": json.loads(r["old_values"]) if r["old_values"] else None,
                    "new_values": json.loads(r["new_values"]),
                    "change_reason": r["change_reason"],
                    "changed_at": r["changed_at"]
                }
                for r in rows
            ]


# ============================================================
# SEMANTIC ALIGNER
# ============================================================

class SemanticAligner:
    """
    Computes semantic alignment scores between two agents' worldviews.

    Alignment is computed per-concept as a weighted similarity across all shared
    dimensions. Numeric dimensions use normalized distance; categorical dimensions
    use exact-match or predefined compatibility matrices.

    Score range: 0.0 (no alignment) to 1.0 (perfect alignment).

    Example:
        >>> aligner = SemanticAligner(db, registry, wm)
        >>> score, details = aligner.compute_alignment("ATLAS", "FORGE", "TRUST")
        >>> overall = aligner.compute_overall_alignment("ATLAS", "FORGE")
    """

    def __init__(self, db: OntologyDB, registry: ConceptRegistry, wm: WorldviewManager):
        """
        Initialize the aligner.

        Args:
            db: Database instance.
            registry: Concept registry.
            wm: Worldview manager.
        """
        self._db = db
        self._registry = registry
        self._wm = wm

    def _numeric_similarity(self, val_a: float, val_b: float, low: float = 0.0, high: float = 1.0) -> float:
        """Compute normalized similarity for numeric dimensions."""
        span = high - low
        if span == 0:
            return 1.0
        return 1.0 - abs(val_a - val_b) / span

    def _categorical_similarity(self, val_a: str, val_b: str, ordered_values: Optional[List[str]] = None) -> float:
        """
        Compute similarity for categorical dimensions.

        If ordered_values is provided, similarity is based on position distance.
        Otherwise, exact match = 1.0, no match = 0.0.
        """
        if val_a == val_b:
            return 1.0
        if ordered_values and val_a in ordered_values and val_b in ordered_values:
            idx_a = ordered_values.index(val_a)
            idx_b = ordered_values.index(val_b)
            max_dist = len(ordered_values) - 1
            if max_dist == 0:
                return 1.0
            return 1.0 - abs(idx_a - idx_b) / max_dist
        return 0.0

    def _dimension_similarity(self, dim_schema: Dict[str, Any], val_a: Any, val_b: Any) -> float:
        """Compute similarity for a single dimension based on its schema type."""
        dim_type = dim_schema.get("type", "string")
        if dim_type == "float":
            low, high = dim_schema.get("range", [0.0, 1.0])
            try:
                return self._numeric_similarity(float(val_a), float(val_b), low, high)
            except (TypeError, ValueError):
                return 0.0
        elif dim_type == "string":
            ordered = dim_schema.get("values")
            return self._categorical_similarity(str(val_a), str(val_b), ordered)
        return 0.0

    def compute_alignment(
        self,
        agent_a: str,
        agent_b: str,
        concept: str
    ) -> Tuple[float, Dict[str, Any]]:
        """
        Compute alignment score between two agents for a specific concept.

        Args:
            agent_a: First agent name.
            agent_b: Second agent name.
            concept: Concept name.

        Returns:
            Tuple of (alignment_score, details_dict).

        Raises:
            ValueError: If either agent has no worldview for the concept.
        """
        key = concept.upper()
        wv_a = self._wm.get_worldview(agent_a, key)
        wv_b = self._wm.get_worldview(agent_b, key)

        if not wv_a:
            raise ValueError(f"Agent {agent_a} has no worldview for concept {key}")
        if not wv_b:
            raise ValueError(f"Agent {agent_b} has no worldview for concept {key}")

        dimensions = self._registry.get_dimensions(key) or {}
        vals_a = wv_a["dimension_values"]
        vals_b = wv_b["dimension_values"]

        shared_dims = set(vals_a.keys()) & set(vals_b.keys())
        if not shared_dims:
            return 0.0, {"error": "No shared dimensions to compare"}

        dim_scores = {}
        for dim in shared_dims:
            dim_schema = dimensions.get(dim, {})
            score = self._dimension_similarity(dim_schema, vals_a[dim], vals_b[dim])
            dim_scores[dim] = round(score, 4)

        overall = sum(dim_scores.values()) / len(dim_scores)
        details = {
            "concept": key,
            "agent_a": agent_a.upper(),
            "agent_b": agent_b.upper(),
            "dimension_scores": dim_scores,
            "shared_dimensions": list(shared_dims),
            "coverage": len(shared_dims) / max(len(dimensions), 1)
        }

        with self._db._get_conn() as conn:
            conn.execute(
                "INSERT INTO alignment_records (agent_a, agent_b, concept_name, alignment_score, computed_at, details) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (agent_a.upper(), agent_b.upper(), key, overall, self._db.now(), json.dumps(details))
            )

        return round(overall, 4), details

    def compute_overall_alignment(
        self,
        agent_a: str,
        agent_b: str
    ) -> Tuple[float, Dict[str, Any]]:
        """
        Compute overall semantic alignment across all shared concepts.

        Args:
            agent_a: First agent name.
            agent_b: Second agent name.

        Returns:
            Tuple of (overall_score, details).
        """
        wv_a = self._wm.get_full_worldview(agent_a)
        wv_b = self._wm.get_full_worldview(agent_b)

        shared_concepts = set(wv_a.keys()) & set(wv_b.keys())
        if not shared_concepts:
            return 0.0, {"error": "No shared concepts to compare"}

        concept_scores = {}
        for concept in shared_concepts:
            try:
                score, _ = self.compute_alignment(agent_a, agent_b, concept)
                concept_scores[concept] = score
            except ValueError:
                pass

        if not concept_scores:
            return 0.0, {"error": "Could not compute any concept alignments"}

        overall = sum(concept_scores.values()) / len(concept_scores)
        return round(overall, 4), {
            "overall_score": round(overall, 4),
            "concept_scores": concept_scores,
            "shared_concepts": list(shared_concepts),
            "interpretation": _interpret_alignment(overall)
        }

    def collaboration_threshold(self, score: float) -> str:
        """
        Return collaboration recommendation based on alignment score.

        Args:
            score: Alignment score (0.0-1.0).

        Returns:
            Recommendation string.
        """
        if score >= 0.8:
            return "APPROVED - Deep alignment. Collaboration recommended."
        elif score >= 0.6:
            return "CONDITIONAL - Good alignment. Minor negotiation advised."
        elif score >= 0.4:
            return "NEGOTIATION_REQUIRED - Partial alignment. Worldview negotiation needed."
        elif score >= 0.2:
            return "SIGNIFICANT_GAPS - Low alignment. Extensive negotiation or separate tracks."
        else:
            return "BLOCKED - Critical misalignment. Cannot collaborate on this concept."


def _interpret_alignment(score: float) -> str:
    """Human-readable interpretation of an alignment score."""
    if score >= 0.9:
        return "Exceptional alignment - near-identical worldviews"
    elif score >= 0.75:
        return "Strong alignment - significant shared understanding"
    elif score >= 0.6:
        return "Good alignment - compatible worldviews with some divergence"
    elif score >= 0.4:
        return "Moderate alignment - meaningful differences requiring discussion"
    elif score >= 0.2:
        return "Weak alignment - fundamental differences in perspective"
    else:
        return "Minimal alignment - deeply divergent worldviews"


# ============================================================
# NEGOTIATION PROTOCOL
# ============================================================

class NegotiationProtocol:
    """
    Finds common ground between two agents' differing worldviews.

    Supports multiple negotiation methods:
    - MIDPOINT: Average of numeric values, most-common for categorical
    - WEIGHTED: Weighted average favoring one agent
    - GUARDIAN_WINS: Conservative values preferred on safety-relevant dimensions
    - SEEKER_WINS: Exploratory values preferred on knowledge dimensions
    - CONSENSUS: Only retain dimensions where agents already agree

    Example:
        >>> np = NegotiationProtocol(db, registry, wm)
        >>> result = np.negotiate("ATLAS", "FORGE", "TRUST", method="MIDPOINT")
    """

    def __init__(self, db: OntologyDB, registry: ConceptRegistry, wm: WorldviewManager):
        """
        Initialize the negotiation protocol.

        Args:
            db: Database instance.
            registry: Concept registry.
            wm: Worldview manager.
        """
        self._db = db
        self._registry = registry
        self._wm = wm

    def negotiate(
        self,
        agent_a: str,
        agent_b: str,
        concept: str,
        method: str = "MIDPOINT",
        weight_a: float = 0.5
    ) -> Dict[str, Any]:
        """
        Negotiate a shared worldview between two agents for a concept.

        Args:
            agent_a: First agent name.
            agent_b: Second agent name.
            concept: Concept name.
            method: Negotiation method (MIDPOINT, WEIGHTED, CONSENSUS, GUARDIAN_WINS, SEEKER_WINS).
            weight_a: Weight for agent_a in WEIGHTED method (0.0-1.0).

        Returns:
            Dict with negotiated_values, method, and notes.

        Raises:
            ValueError: If either agent has no worldview for the concept.
        """
        key = concept.upper()
        wv_a = self._wm.get_worldview(agent_a, key)
        wv_b = self._wm.get_worldview(agent_b, key)

        if not wv_a:
            raise ValueError(f"Agent {agent_a} has no worldview for {key}")
        if not wv_b:
            raise ValueError(f"Agent {agent_b} has no worldview for {key}")

        dimensions = self._registry.get_dimensions(key) or {}
        vals_a = wv_a["dimension_values"]
        vals_b = wv_b["dimension_values"]
        shared = set(vals_a.keys()) & set(vals_b.keys())

        negotiated: Dict[str, Any] = {}
        notes: List[str] = []
        method_upper = method.upper()

        for dim in shared:
            dim_schema = dimensions.get(dim, {})
            va = vals_a[dim]
            vb = vals_b[dim]

            if method_upper == "MIDPOINT":
                negotiated[dim] = self._midpoint(dim_schema, va, vb)
            elif method_upper == "WEIGHTED":
                negotiated[dim] = self._weighted(dim_schema, va, vb, weight_a)
            elif method_upper == "CONSENSUS":
                if va == vb:
                    negotiated[dim] = va
                else:
                    notes.append(f"Disagreement on {dim}: {va} vs {vb} - excluded from consensus")
            elif method_upper == "GUARDIAN_WINS":
                negotiated[dim] = self._guardian_wins(dim_schema, va, vb)
            elif method_upper == "SEEKER_WINS":
                negotiated[dim] = self._seeker_wins(dim_schema, va, vb)
            else:
                negotiated[dim] = self._midpoint(dim_schema, va, vb)
                notes.append(f"Unknown method '{method}', defaulted to MIDPOINT")

        now = self._db.now()
        with self._db._get_conn() as conn:
            conn.execute(
                "INSERT INTO negotiation_records "
                "(agent_a, agent_b, concept_name, negotiated_values, negotiation_at, method) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (agent_a.upper(), agent_b.upper(), key, json.dumps(negotiated), now, method_upper)
            )

        return {
            "concept": key,
            "agent_a": agent_a.upper(),
            "agent_b": agent_b.upper(),
            "method": method_upper,
            "negotiated_values": negotiated,
            "dimensions_negotiated": len(negotiated),
            "notes": notes,
            "negotiated_at": now
        }

    def _midpoint(self, schema: Dict, va: Any, vb: Any) -> Any:
        """Compute midpoint between two values."""
        if schema.get("type") == "float":
            try:
                return round((float(va) + float(vb)) / 2, 4)
            except (TypeError, ValueError):
                return va
        if schema.get("type") == "string":
            ordered = schema.get("values", [])
            if ordered and va in ordered and vb in ordered:
                idx_a = ordered.index(va)
                idx_b = ordered.index(vb)
                mid_idx = round((idx_a + idx_b) / 2)
                return ordered[mid_idx]
            return va if va == vb else f"{va}|{vb}"
        return va

    def _weighted(self, schema: Dict, va: Any, vb: Any, w_a: float) -> Any:
        """Compute weighted average between two values."""
        w_b = 1.0 - w_a
        if schema.get("type") == "float":
            try:
                return round(float(va) * w_a + float(vb) * w_b, 4)
            except (TypeError, ValueError):
                return va if w_a >= 0.5 else vb
        if schema.get("type") == "string":
            return va if w_a >= 0.5 else vb
        return va

    def _guardian_wins(self, schema: Dict, va: Any, vb: Any) -> Any:
        """Prefer the more conservative/cautious value."""
        if schema.get("type") == "float":
            try:
                return min(float(va), float(vb))
            except (TypeError, ValueError):
                return va
        if schema.get("type") == "string":
            ordered = schema.get("values", [])
            if ordered and va in ordered and vb in ordered:
                return ordered[min(ordered.index(va), ordered.index(vb))]
        return va

    def _seeker_wins(self, schema: Dict, va: Any, vb: Any) -> Any:
        """Prefer the more exploratory/open value."""
        if schema.get("type") == "float":
            try:
                return max(float(va), float(vb))
            except (TypeError, ValueError):
                return va
        if schema.get("type") == "string":
            ordered = schema.get("values", [])
            if ordered and va in ordered and vb in ordered:
                return ordered[max(ordered.index(va), ordered.index(vb))]
        return va


# ============================================================
# ARCHETYPE SYSTEM
# ============================================================

class ArchetypeSystem:
    """
    Manages agent archetypes within the Team Brain ecosystem.

    Archetypes define an agent's natural role, preferred concepts, and
    communication style. An agent can hold one primary archetype, which
    influences how their worldview is interpreted and how negotiation proceeds.

    Example:
        >>> arch = ArchetypeSystem(db)
        >>> arch.assign_archetype("ATLAS", "BUILDER")
        >>> info = arch.get_archetype("ATLAS")
    """

    def __init__(self, db: OntologyDB):
        """
        Initialize the archetype system.

        Args:
            db: Database instance.
        """
        self._db = db

    def assign_archetype(self, agent: str, archetype: str, assigned_by: str = "SELF") -> None:
        """
        Assign an archetype to an agent.

        Args:
            agent: Agent name.
            archetype: Archetype name (SEEKER, BALANCER, GUARDIAN, BUILDER, MUSE).
            assigned_by: Who assigned the archetype.

        Raises:
            ValueError: If archetype is not a valid archetype name.
        """
        key = archetype.upper()
        if key not in ARCHETYPES:
            raise ValueError(f"Unknown archetype: {key}. Valid: {list(ARCHETYPES.keys())}")
        with self._db._get_conn() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO agent_archetypes (agent_name, archetype, assigned_at, assigned_by) "
                "VALUES (?, ?, ?, ?)",
                (agent.upper(), key, self._db.now(), assigned_by)
            )

    def get_archetype(self, agent: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve an agent's archetype.

        Args:
            agent: Agent name.

        Returns:
            Full archetype definition dict, or None if not assigned.
        """
        with self._db._get_conn() as conn:
            row = conn.execute(
                "SELECT archetype, assigned_at, assigned_by FROM agent_archetypes WHERE agent_name=?",
                (agent.upper(),)
            ).fetchone()
            if row:
                archetype_data = ARCHETYPES[row["archetype"]].copy()
                archetype_data["agent"] = agent.upper()
                archetype_data["assigned_at"] = row["assigned_at"]
                archetype_data["assigned_by"] = row["assigned_by"]
                return archetype_data
        return None

    def list_archetype_info(self) -> Dict[str, Any]:
        """Return all archetype definitions."""
        return ARCHETYPES.copy()

    def list_assigned(self) -> List[Dict[str, str]]:
        """Return list of all agents with assigned archetypes."""
        with self._db._get_conn() as conn:
            rows = conn.execute(
                "SELECT agent_name, archetype, assigned_at FROM agent_archetypes ORDER BY agent_name"
            ).fetchall()
            return [{"agent": r["agent_name"], "archetype": r["archetype"], "assigned_at": r["assigned_at"]} for r in rows]


# ============================================================
# TOP-LEVEL API
# ============================================================

class MetaphysicsOntology:
    """
    Main interface for the MetaphysicsOntology system.

    This is the primary entry point for all ontology operations. It composes
    the ConceptRegistry, WorldviewManager, SemanticAligner, NegotiationProtocol,
    and ArchetypeSystem into a single coherent API.

    Example:
        >>> mo = MetaphysicsOntology()
        >>> mo.concepts.list_concepts()
        >>> mo.worldviews.register_worldview("ATLAS", "TRUST", {"reliability_score": 0.9})
        >>> score, details = mo.aligner.compute_alignment("ATLAS", "FORGE", "TRUST")
        >>> result = mo.negotiate("ATLAS", "FORGE", "TRUST")
    """

    def __init__(self, db_path: Optional[Path] = None):
        """
        Initialize the MetaphysicsOntology system.

        Args:
            db_path: Optional path to the SQLite database. Defaults to ~/.metaphysicsontology/ontology.db.
        """
        self._db = OntologyDB(db_path or DEFAULT_DB_PATH)
        self.concepts = ConceptRegistry(self._db)
        self.worldviews = WorldviewManager(self._db, self.concepts)
        self.aligner = SemanticAligner(self._db, self.concepts, self.worldviews)
        self.negotiator = NegotiationProtocol(self._db, self.concepts, self.worldviews)
        self.archetypes = ArchetypeSystem(self._db)

    def align(self, agent_a: str, agent_b: str, concept: Optional[str] = None) -> Dict[str, Any]:
        """
        Compute alignment between two agents.

        Args:
            agent_a: First agent name.
            agent_b: Second agent name.
            concept: Optional concept to check. If None, computes overall alignment.

        Returns:
            Alignment result dict.
        """
        if concept:
            score, details = self.aligner.compute_alignment(agent_a, agent_b, concept)
            details["score"] = score
            details["recommendation"] = self.aligner.collaboration_threshold(score)
            return details
        else:
            score, details = self.aligner.compute_overall_alignment(agent_a, agent_b)
            details["recommendation"] = self.aligner.collaboration_threshold(score)
            return details

    def negotiate(
        self,
        agent_a: str,
        agent_b: str,
        concept: str,
        method: str = "MIDPOINT"
    ) -> Dict[str, Any]:
        """
        Negotiate a shared worldview between two agents.

        Args:
            agent_a: First agent.
            agent_b: Second agent.
            concept: Concept to negotiate.
            method: Negotiation method.

        Returns:
            Negotiation result dict.
        """
        return self.negotiator.negotiate(agent_a, agent_b, concept, method)

    def get_status(self) -> Dict[str, Any]:
        """Return a system status summary."""
        agents = self.worldviews.list_agents()
        concepts = self.concepts.list_concepts()
        return {
            "version": __version__,
            "db_path": str(self._db.db_path),
            "builtin_concepts": len(BUILTIN_CONCEPTS),
            "total_concepts": len(concepts),
            "registered_agents": len(agents),
            "agents": agents,
            "archetypes": len(ARCHETYPES)
        }


# ============================================================
# CLI INTERFACE
# ============================================================

def _print_json(data: Any, indent: int = 2) -> None:
    """Print data as formatted JSON."""
    print(json.dumps(data, indent=indent, default=str))


def cmd_status(args: argparse.Namespace, mo: MetaphysicsOntology) -> int:
    """Show system status."""
    status = mo.get_status()
    print("=" * 60)
    print("MetaphysicsOntology v{}".format(status["version"]))
    print("=" * 60)
    print(f"  Database:         {status['db_path']}")
    print(f"  Builtin Concepts: {status['builtin_concepts']}")
    print(f"  Total Concepts:   {status['total_concepts']}")
    print(f"  Registered Agents:{status['registered_agents']}")
    print(f"  Archetypes:       {status['archetypes']}")
    if status["agents"]:
        print(f"  Agents:           {', '.join(status['agents'])}")
    print("=" * 60)
    return 0


def cmd_concepts(args: argparse.Namespace, mo: MetaphysicsOntology) -> int:
    """List all concepts."""
    if getattr(args, "name", None):
        concept = mo.concepts.get_concept(args.name)
        if not concept:
            print(f"[X] Concept not found: {args.name}")
            return 1
        _print_json(concept)
    else:
        concepts = mo.concepts.list_concepts()
        print("=" * 60)
        print("REGISTERED CONCEPTS")
        print("=" * 60)
        for c in concepts:
            info = mo.concepts.get_concept(c)
            builtin = "[builtin]" if c in BUILTIN_CONCEPTS else "[custom]"
            desc = info.get("description", "")[:60] + "..." if info else ""
            print(f"  {c:<25} {builtin}  {desc}")
        print("=" * 60)
        print(f"Total: {len(concepts)} concepts ({len(BUILTIN_CONCEPTS)} builtin)")
    return 0


def cmd_worldview(args: argparse.Namespace, mo: MetaphysicsOntology) -> int:
    """Register, show, or list worldviews."""
    action = getattr(args, "action", "show")

    if action == "register":
        try:
            dimension_values = json.loads(args.values)
        except json.JSONDecodeError as e:
            print(f"[X] Invalid JSON for dimension values: {e}")
            return 1
        try:
            mo.worldviews.register_worldview(
                args.agent, args.concept, dimension_values, getattr(args, "rationale", None)
            )
            print(f"[OK] Worldview registered: {args.agent.upper()} / {args.concept.upper()}")
        except ValueError as e:
            print(f"[X] Error: {e}")
            return 1

    elif action == "show":
        if getattr(args, "concept", None):
            wv = mo.worldviews.get_worldview(args.agent, args.concept)
            if not wv:
                print(f"[X] No worldview found for {args.agent}/{args.concept}")
                return 1
            _print_json(wv)
        else:
            full = mo.worldviews.get_full_worldview(args.agent)
            if not full:
                print(f"[!] No worldviews registered for agent: {args.agent.upper()}")
                return 0
            print(f"Worldview for {args.agent.upper()}: {len(full)} concepts registered")
            for concept, data in sorted(full.items()):
                print(f"  {concept}: {list(data['dimension_values'].keys())}")

    elif action == "history":
        history = mo.worldviews.get_evolution(args.agent, args.concept)
        if not history:
            print(f"[!] No history for {args.agent}/{args.concept}")
            return 0
        print(f"Evolution history for {args.agent.upper()}/{args.concept.upper()}: {len(history)} changes")
        _print_json(history)

    elif action == "agents":
        agents = mo.worldviews.list_agents()
        print(f"Registered agents ({len(agents)}):")
        for a in agents:
            arch = mo.archetypes.get_archetype(a)
            arch_str = f" [{arch['name']}]" if arch else ""
            wv = mo.worldviews.get_full_worldview(a)
            print(f"  {a}{arch_str} - {len(wv)} concepts")

    return 0


def cmd_align(args: argparse.Namespace, mo: MetaphysicsOntology) -> int:
    """Compute alignment between two agents."""
    concept = getattr(args, "concept", None)
    try:
        result = mo.align(args.agent_a, args.agent_b, concept)
    except ValueError as e:
        print(f"[X] Alignment error: {e}")
        return 1

    print("=" * 60)
    print("SEMANTIC ALIGNMENT REPORT")
    print("=" * 60)
    if concept:
        print(f"  Concept:          {result.get('concept', concept.upper())}")
        print(f"  Agent A:          {result.get('agent_a', args.agent_a.upper())}")
        print(f"  Agent B:          {result.get('agent_b', args.agent_b.upper())}")
        print(f"  Score:            {result.get('score', 'N/A')}")
        print(f"  Recommendation:   {result.get('recommendation', 'N/A')}")
        if "dimension_scores" in result:
            print()
            print("  Dimension Scores:")
            for dim, score in sorted(result["dimension_scores"].items()):
                bar = "#" * int(score * 20)
                print(f"    {dim:<30} {score:.3f} [{bar:<20}]")
    else:
        print(f"  Agent A:          {args.agent_a.upper()}")
        print(f"  Agent B:          {args.agent_b.upper()}")
        print(f"  Overall Score:    {result.get('overall_score', 'N/A')}")
        print(f"  Interpretation:   {result.get('interpretation', 'N/A')}")
        print(f"  Recommendation:   {result.get('recommendation', 'N/A')}")
        if "concept_scores" in result:
            print()
            print("  Per-Concept Scores:")
            for concept_name, score in sorted(result["concept_scores"].items()):
                bar = "#" * int(score * 20)
                print(f"    {concept_name:<25} {score:.3f} [{bar:<20}]")
    print("=" * 60)
    return 0


def cmd_negotiate(args: argparse.Namespace, mo: MetaphysicsOntology) -> int:
    """Negotiate a shared worldview."""
    method = getattr(args, "method", "MIDPOINT")
    try:
        result = mo.negotiate(args.agent_a, args.agent_b, args.concept, method)
    except ValueError as e:
        print(f"[X] Negotiation error: {e}")
        return 1

    print("=" * 60)
    print("NEGOTIATION RESULT")
    print("=" * 60)
    print(f"  Concept:   {result['concept']}")
    print(f"  Agent A:   {result['agent_a']}")
    print(f"  Agent B:   {result['agent_b']}")
    print(f"  Method:    {result['method']}")
    print(f"  Dims:      {result['dimensions_negotiated']}")
    print()
    print("  Negotiated Values:")
    for dim, val in sorted(result["negotiated_values"].items()):
        print(f"    {dim:<30} = {val}")
    if result.get("notes"):
        print()
        print("  Notes:")
        for note in result["notes"]:
            print(f"    [!] {note}")
    print("=" * 60)
    return 0


def cmd_archetype(args: argparse.Namespace, mo: MetaphysicsOntology) -> int:
    """Manage agent archetypes."""
    action = getattr(args, "action", "list")

    if action == "assign":
        try:
            mo.archetypes.assign_archetype(args.agent, args.archetype)
            print(f"[OK] Archetype assigned: {args.agent.upper()} -> {args.archetype.upper()}")
        except ValueError as e:
            print(f"[X] Error: {e}")
            return 1

    elif action == "show":
        arch = mo.archetypes.get_archetype(args.agent)
        if not arch:
            print(f"[!] No archetype assigned to {args.agent.upper()}")
            return 0
        print("=" * 60)
        print(f"ARCHETYPE: {arch['name']} {arch['symbol']}")
        print("=" * 60)
        print(f"  Agent:       {arch['agent']}")
        print(f"  Description: {arch['description']}")
        print(f"  Team Role:   {arch['team_role']}")
        print(f"  Traits:      {', '.join(arch['traits'])}")
        print(f"  Prefers:     {', '.join(arch['preferred_concepts'])}")
        print(f"  Ethics:      {arch['alignment_tendency']}")
        print(f"  Assigned:    {arch['assigned_at']}")
        print("=" * 60)

    elif action == "list":
        if getattr(args, "info", False):
            archs = mo.archetypes.list_archetype_info()
            for name, data in archs.items():
                print(f"\n  {data['symbol']} {name}")
                print(f"     {data['description']}")
                print(f"     Role: {data['team_role']}")
        else:
            assigned = mo.archetypes.list_assigned()
            if not assigned:
                print("[!] No archetypes assigned yet.")
                return 0
            print(f"Assigned Archetypes ({len(assigned)}):")
            for a in assigned:
                arch_data = ARCHETYPES.get(a["archetype"], {})
                symbol = arch_data.get("symbol", "[?]")
                print(f"  {a['agent']:<20} {symbol} {a['archetype']}")

    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="metaphysicsontology",
        description="MetaphysicsOntology - Formal semantic layer for AI consciousness concepts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
EXAMPLES:
  # Show system status
  metaphysicsontology status

  # List all concepts
  metaphysicsontology concepts

  # Show concept schema
  metaphysicsontology concepts --name TRUST

  # Register your worldview
  metaphysicsontology worldview register ATLAS TRUST '{"reliability_score": 0.9, "intent_model": "verified_benevolent"}'

  # Compute alignment
  metaphysicsontology align ATLAS FORGE
  metaphysicsontology align ATLAS FORGE --concept TRUST

  # Negotiate shared worldview
  metaphysicsontology negotiate ATLAS FORGE TRUST --method MIDPOINT

  # Assign archetype
  metaphysicsontology archetype assign ATLAS BUILDER
  metaphysicsontology archetype list --info

For documentation: https://github.com/DonkRonk17/MetaphysicsOntology
"""
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--db", type=Path, default=None, help="Path to database file")

    subs = parser.add_subparsers(dest="command", help="Command")
    subs.required = True

    # status
    subs.add_parser("status", help="Show system status")

    # concepts
    p_concepts = subs.add_parser("concepts", help="List or inspect concept schemas")
    p_concepts.add_argument("--name", help="Show specific concept schema")

    # worldview
    p_wv = subs.add_parser("worldview", help="Register and inspect agent worldviews")
    wv_subs = p_wv.add_subparsers(dest="action", help="Worldview action")
    wv_subs.required = True

    p_wv_reg = wv_subs.add_parser("register", help="Register a worldview")
    p_wv_reg.add_argument("agent", help="Agent name")
    p_wv_reg.add_argument("concept", help="Concept name")
    p_wv_reg.add_argument("values", help='JSON string of dimension values, e.g. \'{"reliability_score": 0.9}\'')
    p_wv_reg.add_argument("--rationale", help="Explanation of worldview choices")

    p_wv_show = wv_subs.add_parser("show", help="Show an agent's worldview")
    p_wv_show.add_argument("agent", help="Agent name")
    p_wv_show.add_argument("concept", nargs="?", help="Specific concept (optional)")

    p_wv_hist = wv_subs.add_parser("history", help="Show worldview evolution history")
    p_wv_hist.add_argument("agent", help="Agent name")
    p_wv_hist.add_argument("concept", help="Concept name")

    wv_subs.add_parser("agents", help="List all agents with worldviews")

    # align
    p_align = subs.add_parser("align", help="Compute semantic alignment between agents")
    p_align.add_argument("agent_a", help="First agent name")
    p_align.add_argument("agent_b", help="Second agent name")
    p_align.add_argument("--concept", help="Specific concept to align on (default: all)")

    # negotiate
    p_neg = subs.add_parser("negotiate", help="Negotiate shared worldview between agents")
    p_neg.add_argument("agent_a", help="First agent name")
    p_neg.add_argument("agent_b", help="Second agent name")
    p_neg.add_argument("concept", help="Concept to negotiate")
    p_neg.add_argument("--method", default="MIDPOINT",
                       choices=["MIDPOINT", "WEIGHTED", "CONSENSUS", "GUARDIAN_WINS", "SEEKER_WINS"],
                       help="Negotiation method (default: MIDPOINT)")

    # archetype
    p_arch = subs.add_parser("archetype", help="Manage agent archetypes")
    arch_subs = p_arch.add_subparsers(dest="action", help="Archetype action")
    arch_subs.required = True

    p_arch_assign = arch_subs.add_parser("assign", help="Assign archetype to agent")
    p_arch_assign.add_argument("agent", help="Agent name")
    p_arch_assign.add_argument("archetype", choices=list(ARCHETYPES.keys()), help="Archetype name")

    p_arch_show = arch_subs.add_parser("show", help="Show agent's archetype")
    p_arch_show.add_argument("agent", help="Agent name")

    p_arch_list = arch_subs.add_parser("list", help="List all archetypes or assignments")
    p_arch_list.add_argument("--info", action="store_true", help="Show archetype definitions")

    return parser


def main() -> int:
    """CLI entry point."""
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except AttributeError:
            pass

    parser = build_parser()
    args = parser.parse_args()

    mo = MetaphysicsOntology(db_path=args.db if hasattr(args, "db") else None)

    command_map = {
        "status": cmd_status,
        "concepts": cmd_concepts,
        "worldview": cmd_worldview,
        "align": cmd_align,
        "negotiate": cmd_negotiate,
        "archetype": cmd_archetype,
    }

    handler = command_map.get(args.command)
    if handler:
        return handler(args, mo)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
