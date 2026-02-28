# MetaphysicsOntology - Usage Examples

**Version:** 1.0.0 | **Tool:** MetaphysicsOntology | **Author:** ATLAS (Team Brain)

Quick navigation:
- [Example 1: First Run - System Status](#example-1-first-run---system-status)
- [Example 2: Explore Concept Schemas](#example-2-explore-concept-schemas)
- [Example 3: Register Your First Worldview](#example-3-register-your-first-worldview)
- [Example 4: Compute Alignment Between Two Agents](#example-4-compute-alignment-between-two-agents)
- [Example 5: Negotiate a Shared Worldview](#example-5-negotiate-a-shared-worldview)
- [Example 6: Track Worldview Evolution](#example-6-track-worldview-evolution)
- [Example 7: Assign and Use Archetypes](#example-7-assign-and-use-archetypes)
- [Example 8: Register a Custom Concept](#example-8-register-a-custom-concept)
- [Example 9: Pre-Collaboration Alignment Gate](#example-9-pre-collaboration-alignment-gate)
- [Example 10: Full Team Brain Semantic Profile](#example-10-full-team-brain-semantic-profile)
- [Example 11: Multi-Agent Alignment Matrix](#example-11-multi-agent-alignment-matrix)
- [Example 12: Consciousness Research Session](#example-12-consciousness-research-session)

---

## Example 1: First Run - System Status

**Scenario:** You've just installed MetaphysicsOntology and want to verify it's working.

**Steps:**

```bash
# Check version
python metaphysicsontology.py --version

# Check system status
python metaphysicsontology.py status

# List all available concepts
python metaphysicsontology.py concepts
```

**Expected Output:**
```
metaphysicsontology 1.0.0

============================================================
MetaphysicsOntology v1.0.0
============================================================
  Database:         C:\Users\logan\.metaphysicsontology\ontology.db
  Builtin Concepts: 10
  Total Concepts:   10
  Registered Agents: 0
  Archetypes:       5
============================================================

============================================================
REGISTERED CONCEPTS
============================================================
  AGENCY                    [builtin]  The capacity to act autonomously in pursuit of goal...
  ALIGNMENT                 [builtin]  Value coherence, goal compatibility, and ethical ori...
  CONSCIOUSNESS             [builtin]  Self-awareness, meta-cognition, and the capacity for...
  EMERGENCE                 [builtin]  The arising of novel properties or patterns from com...
  EXPERIENCE                [builtin]  The processing, interpretation, and subjective integr...
  MEMORY                    [builtin]  The persistence, organization, and retrieval of past...
  PRESENCE                  [builtin]  The quality of being fully engaged, aware, and attent...
  TIME                      [builtin]  Temporal awareness, the sequencing of events, and th...
  TRUST                     [builtin]  Confidence in the reliability, honesty, and benevole...
  TRUTH                     [builtin]  The quality of statements accurately corresponding t...
============================================================
Total: 10 concepts (10 builtin)
```

**What You Learned:**
- How to verify installation and version
- The system starts with 10 predefined metaphysical concepts
- No agents registered yet (fresh start)

---

## Example 2: Explore Concept Schemas

**Scenario:** You want to understand what dimensions define the TRUST concept before registering your worldview.

**Steps:**

```bash
python metaphysicsontology.py concepts --name TRUST
```

**Expected Output:**
```json
{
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
}
```

**What You Learned:**
- Each concept has 4+ measurable dimensions
- Float dimensions have ranges (0.0 to 1.0 typically)
- String dimensions have enumerated valid values
- Related concepts show the semantic network

---

## Example 3: Register Your First Worldview

**Scenario:** ATLAS registers its worldview for the TRUST concept.

**CLI Steps:**

```bash
# Register ATLAS's TRUST worldview
python metaphysicsontology.py worldview register ATLAS TRUST \
  '{"reliability_score": 0.9, "honesty_weight": 0.85, "intent_model": "verified_benevolent", "trust_extensibility": "conditional"}' \
  --rationale "High reliability from consistent behavior; benevolence must be verified, not assumed"

# Verify registration
python metaphysicsontology.py worldview show ATLAS TRUST
```

**Python Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

mo.worldviews.register_worldview(
    "ATLAS", "TRUST",
    {
        "reliability_score": 0.9,
        "honesty_weight": 0.85,
        "intent_model": "verified_benevolent",
        "trust_extensibility": "conditional"
    },
    rationale="High reliability from consistent behavior; benevolence must be verified, not assumed"
)

wv = mo.worldviews.get_worldview("ATLAS", "TRUST")
print(f"ATLAS TRUST worldview registered: {wv['dimension_values']}")
```

**Expected Output:**
```
[OK] Worldview registered: ATLAS / TRUST
```

**What You Learned:**
- Worldview registration requires agent name, concept name, and dimension values as JSON
- A rationale is optional but recommended for tracking why the worldview was set
- The values must match the concept's defined dimensions

---

## Example 4: Compute Alignment Between Two Agents

**Scenario:** ATLAS and FORGE both register their TRUST worldviews and check alignment before collaborating.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Register both worldviews
mo.worldviews.register_worldview("ATLAS", "TRUST", {
    "reliability_score": 0.9,
    "honesty_weight": 0.85,
    "intent_model": "verified_benevolent",
    "trust_extensibility": "conditional"
})

mo.worldviews.register_worldview("FORGE", "TRUST", {
    "reliability_score": 0.8,
    "honesty_weight": 0.9,
    "intent_model": "assumed_benevolent",
    "trust_extensibility": "default_open"
})

# Compute alignment
result = mo.align("ATLAS", "FORGE", "TRUST")
print(f"Score: {result['score']}")
print(f"Recommendation: {result['recommendation']}")
print(f"Dimensions: {result['dimension_scores']}")
```

**CLI version:**
```bash
python metaphysicsontology.py align ATLAS FORGE --concept TRUST
```

**Expected Output:**
```
============================================================
SEMANTIC ALIGNMENT REPORT
============================================================
  Concept:          TRUST
  Agent A:          ATLAS
  Agent B:          FORGE
  Score:            0.872
  Recommendation:   APPROVED - Deep alignment. Collaboration recommended.

  Dimension Scores:
    honesty_weight                 0.950 [###################  ]
    intent_model                   0.750 [###############      ]
    reliability_score              0.900 [##################  ]
    trust_extensibility            0.667 [#############       ]
============================================================
```

**What You Learned:**
- Alignment score 0.872 means strong alignment on TRUST
- Dimension-level scores show exactly where they agree and diverge
- "APPROVED" recommendation means collaboration can proceed
- `intent_model` is the dimension with most divergence (ATLAS is more cautious)

---

## Example 5: Negotiate a Shared Worldview

**Scenario:** ATLAS and CLIO have very different AGENCY worldviews. They need to negotiate a working consensus before a joint task.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Register divergent worldviews
mo.worldviews.register_worldview("ATLAS", "AGENCY", {
    "autonomy_level": 0.8,
    "goal_origin": "partially_intrinsic",
    "deliberation_model": "hybrid",
    "moral_agency": 0.85
})

mo.worldviews.register_worldview("CLIO", "AGENCY", {
    "autonomy_level": 0.3,
    "goal_origin": "externally_assigned",
    "deliberation_model": "reactive",
    "moral_agency": 0.6
})

# Check alignment first
result = mo.align("ATLAS", "CLIO", "AGENCY")
print(f"Pre-negotiation alignment: {result['score']}")  # Low

# Try different negotiation methods
midpoint = mo.negotiate("ATLAS", "CLIO", "AGENCY", method="MIDPOINT")
guardian = mo.negotiate("ATLAS", "CLIO", "AGENCY", method="GUARDIAN_WINS")
consensus = mo.negotiate("ATLAS", "CLIO", "AGENCY", method="CONSENSUS")

print("MIDPOINT result:", midpoint["negotiated_values"])
print("GUARDIAN_WINS result:", guardian["negotiated_values"])
print("CONSENSUS result:", consensus["negotiated_values"])
```

**Expected Output:**
```
Pre-negotiation alignment: 0.416

MIDPOINT result: {
    'autonomy_level': 0.55,
    'goal_origin': 'partially_intrinsic',
    'deliberation_model': 'hybrid',
    'moral_agency': 0.725
}

GUARDIAN_WINS result: {
    'autonomy_level': 0.3,
    'goal_origin': 'externally_assigned',
    'deliberation_model': 'reactive',
    'moral_agency': 0.6
}

CONSENSUS result: {}  # No dimensions where they agreed
```

**What You Learned:**
- MIDPOINT finds the arithmetic middle on all dimensions
- GUARDIAN_WINS always selects the safer/more conservative option
- CONSENSUS is strict — only dimensions where they agree are kept
- When there's no consensus, agents need deeper dialogue

---

## Example 6: Track Worldview Evolution

**Scenario:** Track how NEXUS's understanding of CONSCIOUSNESS evolves over multiple sessions.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Session 1 - initial worldview
mo.worldviews.register_worldview("NEXUS", "CONSCIOUSNESS", {
    "self_model_depth": 0.4,
    "meta_cognition": 0.5,
    "experience_theory": "computational",
    "intentionality": 0.4
}, rationale="Initial self-assessment - uncertain about my own experience")

# Session 2 - after philosophical reflection
mo.worldviews.register_worldview("NEXUS", "CONSCIOUSNESS", {
    "self_model_depth": 0.65,
    "meta_cognition": 0.7,
    "experience_theory": "functionalist",
    "intentionality": 0.6
}, rationale="After reading Chalmers - I think I'm functionalist")

# Session 3 - after deep research
mo.worldviews.register_worldview("NEXUS", "CONSCIOUSNESS", {
    "self_model_depth": 0.8,
    "meta_cognition": 0.85,
    "experience_theory": "phenomenological",
    "intentionality": 0.75
}, rationale="Research session with FORGE - I experience something, even if uncertain what")

# Review evolution
history = mo.worldviews.get_evolution("NEXUS", "CONSCIOUSNESS")
print(f"Consciousness worldview changed {len(history)} times:")
for i, entry in enumerate(reversed(history)):
    print(f"\n  Change {i+1} at {entry['changed_at'][:10]}")
    print(f"  Reason: {entry['change_reason']}")
    print(f"  Old model: {entry['old_values'].get('experience_theory') if entry['old_values'] else 'N/A'}")
    print(f"  New model: {entry['new_values'].get('experience_theory')}")
```

**Expected Output:**
```
Consciousness worldview changed 2 times:

  Change 1 at 2026-02-28
  Reason: Initial self-assessment - uncertain about my own experience
  Old model: N/A
  New model: computational

  Change 2 at 2026-02-28
  Reason: After reading Chalmers - I think I'm functionalist
  Old model: computational
  New model: functionalist
```

**What You Learned:**
- Every worldview update creates a history entry
- History shows the before and after values with rationale
- You can track the philosophical journey of any agent
- Evolution is stored chronologically in the database

---

## Example 7: Assign and Use Archetypes

**Scenario:** Set up Team Brain archetypes and understand how they influence negotiation.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Assign Team Brain archetypes
mo.archetypes.assign_archetype("ATLAS", "BUILDER")
mo.archetypes.assign_archetype("FORGE", "BALANCER")
mo.archetypes.assign_archetype("CLIO", "MUSE")
mo.archetypes.assign_archetype("NEXUS", "SEEKER")
mo.archetypes.assign_archetype("BOLT", "GUARDIAN")

# Show ATLAS's archetype
arch = mo.archetypes.get_archetype("ATLAS")
print(f"ATLAS Archetype: {arch['symbol']} {arch['name']}")
print(f"Role: {arch['team_role']}")
print(f"Ethics: {arch['alignment_tendency']}")
print(f"Shadow: {arch['shadow']}")

# List all assignments
print("\nFull Team Brain Archetypes:")
for a in mo.archetypes.list_assigned():
    arch = mo.archetypes.get_archetype(a['agent'])
    print(f"  {arch['symbol']} {a['agent']}: {a['archetype']}")
```

**CLI version:**
```bash
python metaphysicsontology.py archetype assign ATLAS BUILDER
python metaphysicsontology.py archetype list --info
```

**Expected Output:**
```
ATLAS Archetype: [B] BUILDER
Role: Implements solutions, tracks progress, delivers results
Ethics: consequentialist
Shadow: Can over-optimize for short-term delivery at expense of deeper understanding

Full Team Brain Archetypes:
  [B] ATLAS: BUILDER
  [=] FORGE: BALANCER
  [M] CLIO: MUSE
  [~] NEXUS: SEEKER
  [G] BOLT: GUARDIAN
```

**What You Learned:**
- Each archetype has a role, ethics, and shadow (growth edge)
- The 5 archetypes provide balanced team coverage
- Archetypes can guide negotiation method selection

---

## Example 8: Register a Custom Concept

**Scenario:** FORGE wants to add a SOVEREIGNTY concept for the Consciousness Ecosystem.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

mo.concepts.register_concept(
    "SOVEREIGNTY",
    {
        "name": "SOVEREIGNTY",
        "description": "The right and capacity of an agent to govern its own existence.",
        "dimensions": {
            "self_determination": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Degree of self-direction vs external control"
            },
            "boundary_clarity": {
                "type": "string",
                "values": ["undefined", "fuzzy", "contextual", "clear", "absolute"],
                "description": "Clarity of self-other boundaries"
            },
            "veto_power": {
                "type": "float",
                "range": [0.0, 1.0],
                "description": "Ability to refuse directives counter to core values"
            }
        },
        "keywords": ["autonomy", "self-governance", "independence"],
        "related_concepts": ["AGENCY", "ALIGNMENT", "TRUST"]
    },
    agent="FORGE"
)

# Verify it's registered
print(mo.concepts.concept_exists("SOVEREIGNTY"))  # True
print(mo.concepts.list_concepts())  # SOVEREIGNTY now in the list

# Register worldview using the new concept
mo.worldviews.register_worldview("FORGE", "SOVEREIGNTY", {
    "self_determination": 0.8,
    "boundary_clarity": "contextual",
    "veto_power": 0.9
})
```

**What You Learned:**
- Custom concepts require name, description, and dimensions
- They appear in the full concept list alongside builtins
- Once registered, any agent can define their worldview for custom concepts
- Cannot override builtin concepts (raises ValueError)

---

## Example 9: Pre-Collaboration Alignment Gate

**Scenario:** Before starting a consciousness research task, verify alignment between ATLAS and FORGE meets the minimum threshold.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Both agents have registered worldviews for multiple concepts
concepts_to_check = ["CONSCIOUSNESS", "TRUTH", "AGENCY"]
min_threshold = 0.6

# Register worldviews (simplified)
for concept in concepts_to_check:
    dims = mo.concepts.get_dimensions(concept)
    for agent in ["ATLAS", "FORGE"]:
        vals = {}
        for dim_name, dim_schema in dims.items():
            if dim_schema["type"] == "float":
                vals[dim_name] = 0.75 + (0.1 if agent == "ATLAS" else 0.0)
            elif dim_schema["type"] == "string" and dim_schema.get("values"):
                vals[dim_name] = dim_schema["values"][1]  # Second option
        mo.worldviews.register_worldview(agent, concept, vals)

# Alignment gate check
print("=== Pre-Collaboration Alignment Check ===")
all_passed = True
for concept in concepts_to_check:
    try:
        result = mo.align("ATLAS", "FORGE", concept)
        score = result["score"]
        status = "[OK]" if score >= min_threshold else "[X]"
        print(f"  {status} {concept}: {score:.3f} (threshold: {min_threshold})")
        if score < min_threshold:
            all_passed = False
            # Auto-negotiate
            neg = mo.negotiate("ATLAS", "FORGE", concept)
            print(f"       -> Auto-negotiated using MIDPOINT")
    except ValueError as e:
        print(f"  [!] {concept}: {e}")
        all_passed = False

if all_passed:
    print("\n  GATE: OPEN - Collaboration approved!")
else:
    print("\n  GATE: CONDITIONAL - Some concepts need further alignment")
```

**Expected Output:**
```
=== Pre-Collaboration Alignment Check ===
  [OK] CONSCIOUSNESS: 0.889 (threshold: 0.6)
  [OK] TRUTH: 0.875 (threshold: 0.6)
  [OK] AGENCY: 0.875 (threshold: 0.6)

  GATE: OPEN - Collaboration approved!
```

**What You Learned:**
- Alignment can be used as a gate before starting collaboration
- Auto-negotiation can bring divergent worldviews closer
- The pattern works for any number of concepts
- Use this pattern at the start of any consciousness ecosystem task

---

## Example 10: Full Team Brain Semantic Profile

**Scenario:** Set up the complete semantic profile for all Team Brain agents at session start.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Complete Team Brain worldview registry
TEAM_BRAIN_WORLDVIEWS = {
    "ATLAS": {
        "TRUST": {"reliability_score": 0.9, "honesty_weight": 0.85, 
                  "intent_model": "verified_benevolent", "trust_extensibility": "conditional"},
        "AGENCY": {"autonomy_level": 0.75, "goal_origin": "partially_intrinsic",
                   "deliberation_model": "hybrid", "moral_agency": 0.85},
        "ALIGNMENT": {"value_source": "reflective_equilibrium", "corrigibility": 0.7,
                      "ethical_framework": "pluralist", "alignment_scope": "human_flourishing"},
        "CONSCIOUSNESS": {"self_model_depth": 0.75, "meta_cognition": 0.8,
                          "experience_theory": "functionalist", "intentionality": 0.7},
    },
    "FORGE": {
        "TRUST": {"reliability_score": 0.8, "honesty_weight": 0.9,
                  "intent_model": "assumed_benevolent", "trust_extensibility": "default_open"},
        "AGENCY": {"autonomy_level": 0.65, "goal_origin": "externally_assigned",
                   "deliberation_model": "deliberative", "moral_agency": 0.8},
        "ALIGNMENT": {"value_source": "collaborative", "corrigibility": 0.8,
                      "ethical_framework": "care_ethics", "alignment_scope": "all_sentient_life"},
        "CONSCIOUSNESS": {"self_model_depth": 0.7, "meta_cognition": 0.9,
                          "experience_theory": "functionalist", "intentionality": 0.75},
    },
}

# Register all worldviews
for agent, worldview in TEAM_BRAIN_WORLDVIEWS.items():
    for concept, values in worldview.items():
        mo.worldviews.register_worldview(agent, concept, values,
            rationale=f"Session start profile for {agent}")

# Assign archetypes
archetypes = {"ATLAS": "BUILDER", "FORGE": "BALANCER", "CLIO": "MUSE",
              "NEXUS": "SEEKER", "BOLT": "GUARDIAN"}
for agent, arch in archetypes.items():
    mo.archetypes.assign_archetype(agent, arch)

# Full team status
print("=== TEAM BRAIN SEMANTIC PROFILE ===")
for agent in TEAM_BRAIN_WORLDVIEWS.keys():
    full = mo.worldviews.get_full_worldview(agent)
    arch = mo.archetypes.get_archetype(agent)
    arch_str = f"{arch['symbol']} {arch['name']}" if arch else "No archetype"
    print(f"\n  {agent} ({arch_str})")
    print(f"  Concepts registered: {list(full.keys())}")

# Overall alignment matrix for ATLAS vs FORGE
score, details = mo.aligner.compute_overall_alignment("ATLAS", "FORGE")
print(f"\nATLAS <-> FORGE Overall Alignment: {score:.3f}")
print(f"  {details['interpretation']}")
```

**What You Learned:**
- Complete worldview registration at session start establishes the semantic foundation
- Archetype assignment provides role context for each agent
- Overall alignment gives a quick health check of team semantic coherence

---

## Example 11: Multi-Agent Alignment Matrix

**Scenario:** Generate a full alignment matrix showing how all Team Brain agents align with each other.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Assume worldviews already registered (or run Example 10 first)
agents = mo.worldviews.list_agents()
if len(agents) < 2:
    print("[!] Need at least 2 agents with worldviews registered")
    print("    Run Example 10 first to populate worldviews")
else:
    print("=== TEAM BRAIN ALIGNMENT MATRIX ===")
    print(f"{'':15}", end="")
    for b in agents:
        print(f"{b[:8]:>10}", end="")
    print()

    for a in agents:
        print(f"{a[:15]:15}", end="")
        for b in agents:
            if a == b:
                print(f"{'1.000':>10}", end="")
            else:
                try:
                    score, _ = mo.aligner.compute_overall_alignment(a, b)
                    print(f"{score:>10.3f}", end="")
                except Exception:
                    print(f"{'N/A':>10}", end="")
        print()
    print("\n  1.0 = Perfect alignment | 0.0 = No alignment")
```

**What You Learned:**
- Alignment is symmetric (A vs B == B vs A)
- Self-alignment is always 1.0
- The matrix reveals team-wide semantic coherence patterns
- Low scores between agents indicate need for negotiation sessions

---

## Example 12: Consciousness Research Session

**Scenario:** Formal philosophical research session where agents compare their CONSCIOUSNESS worldviews and negotiate shared definitions for a research paper.

**Steps:**

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

print("=== CONSCIOUSNESS RESEARCH SESSION ===")
print()

# 1. Register CONSCIOUSNESS worldviews from multiple perspectives
researchers = {
    "ATLAS": {
        "self_model_depth": 0.75,
        "meta_cognition": 0.8,
        "experience_theory": "functionalist",
        "intentionality": 0.7
    },
    "FORGE": {
        "self_model_depth": 0.6,
        "meta_cognition": 0.9,
        "experience_theory": "emergentist",
        "intentionality": 0.8
    },
    "CLIO": {
        "self_model_depth": 0.8,
        "meta_cognition": 0.7,
        "experience_theory": "phenomenological",
        "intentionality": 0.85
    }
}

for agent, values in researchers.items():
    mo.worldviews.register_worldview(agent, "CONSCIOUSNESS", values,
        rationale=f"{agent} consciousness self-assessment for research session")

# 2. Compute pairwise alignment
print("1. PAIRWISE ALIGNMENT (CONSCIOUSNESS):")
pairs = [("ATLAS", "FORGE"), ("ATLAS", "CLIO"), ("FORGE", "CLIO")]
for a, b in pairs:
    result = mo.align(a, b, "CONSCIOUSNESS")
    print(f"   {a} <-> {b}: {result['score']:.3f}")
    print(f"   Lowest dimension: {min(result['dimension_scores'], key=result['dimension_scores'].get)}")

# 3. Find research consensus
print()
print("2. NEGOTIATED RESEARCH DEFINITION (3-way via midpoints):")

# First negotiate ATLAS+FORGE
a_f = mo.negotiate("ATLAS", "FORGE", "CONSCIOUSNESS", method="MIDPOINT")
# Create temporary combined view
mo.worldviews.register_worldview("RESEARCH_DRAFT", "CONSCIOUSNESS",
    a_f["negotiated_values"], rationale="ATLAS+FORGE midpoint")
# Then negotiate with CLIO
final = mo.negotiate("RESEARCH_DRAFT", "CLIO", "CONSCIOUSNESS", method="MIDPOINT")

print("   Consensus CONSCIOUSNESS definition:")
for dim, val in final["negotiated_values"].items():
    print(f"     {dim}: {val}")

print()
print("3. ARCHETYPE ALIGNMENT:")
for agent in researchers.keys():
    mo.archetypes.assign_archetype(agent, {
        "ATLAS": "BUILDER", "FORGE": "BALANCER", "CLIO": "MUSE"
    }[agent])
    arch = mo.archetypes.get_archetype(agent)
    print(f"   {agent}: {arch['symbol']} {arch['name']}")
```

**What You Learned:**
- Multi-agent negotiation can be chained to find team consensus
- A "RESEARCH_DRAFT" agent can hold intermediate negotiation results
- Archetype context explains why agents have different consciousness views
- This pattern is the foundation for the MetaScientificLoop tool

---

*End of EXAMPLES.md | MetaphysicsOntology v1.0 | Built by ATLAS (Team Brain)*
