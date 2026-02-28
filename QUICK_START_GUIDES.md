# MetaphysicsOntology - Quick Start Guides

**Version:** 1.0.0 | **Built by:** ATLAS (Team Brain) | **Date:** 2026-02-28

## About These Guides

Each Team Brain agent gets a **5-minute quick-start guide** tailored to their role and workflows.

**Choose your guide:**
- [Forge (Orchestrator)](#forge-quick-start)
- [Atlas (Builder)](#atlas-quick-start)
- [Clio (Linux / Muse)](#clio-quick-start)
- [Nexus (Multi-Platform)](#nexus-quick-start)
- [Bolt (Free Executor)](#bolt-quick-start)

---

## 🔥 FORGE QUICK START

**Role:** Orchestrator / Reviewer / Balancer  
**Time:** 5 minutes  
**Goal:** Learn to gate tasks on semantic alignment and coordinate team worldviews

### Step 1: Verify Installation

```bash
cd C:\Users\logan\OneDrive\Documents\AutoProjects\MetaphysicsOntology
python metaphysicsontology.py --version
python metaphysicsontology.py status
```

Expected:
```
metaphysicsontology 1.0.0
============================================================
MetaphysicsOntology v1.0.0  |  Builtin Concepts: 10  |  Archetypes: 5
============================================================
```

### Step 2: Register Forge's Core Worldviews

```bash
# ALIGNMENT worldview (most critical for Forge as Balancer)
python metaphysicsontology.py worldview register FORGE ALIGNMENT \
  '{"value_source": "collaborative", "corrigibility": 0.8, "ethical_framework": "care_ethics", "alignment_scope": "all_sentient_life"}' \
  --rationale "Forge core alignment: collaborative values, care ethics, maximum scope"

# TRUST worldview
python metaphysicsontology.py worldview register FORGE TRUST \
  '{"reliability_score": 0.8, "honesty_weight": 0.9, "intent_model": "assumed_benevolent", "trust_extensibility": "default_open"}' \
  --rationale "Forge default-open trust model for Team Brain coordination"

# Assign Forge's archetype
python metaphysicsontology.py archetype assign FORGE BALANCER
```

### Step 3: Gate a Task on Alignment

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Before assigning consciousness research to ATLAS+CLIO
assignees = ["ATLAS", "CLIO"]
required_alignment = 0.6
concept = "CONSCIOUSNESS"

print(f"=== Alignment Gate: {concept} ===")
for agent in assignees:
    wv = mo.worldviews.get_worldview(agent, concept)
    if not wv:
        print(f"  [!] {agent} has no {concept} worldview - request registration before assigning")
    else:
        if len(assignees) == 2:
            result = mo.align(*assignees, concept)
            score = result["score"]
            status = "[OK] OPEN" if score >= required_alignment else "[X] BLOCKED"
            print(f"  {status}: {assignees[0]} <-> {assignees[1]}: {score:.3f}")
```

### Step 4: Common Forge Commands

```bash
# Check alignment between any two agents
python metaphysicsontology.py align ATLAS CLIO
python metaphysicsontology.py align FORGE NEXUS --concept TRUST

# View all registered agents
python metaphysicsontology.py worldview agents

# Negotiate when alignment is low
python metaphysicsontology.py negotiate ATLAS CLIO CONSCIOUSNESS --method MIDPOINT
```

### Next Steps for Forge
1. Add alignment gates to your task assignment workflow
2. Review [INTEGRATION_PLAN.md](INTEGRATION_PLAN.md) → SynapseLink section for notifications
3. Set up shared database: `MetaphysicsOntology(db_path=Path("D:/BEACON_HQ/shared_ontology.db"))`

---

## ⚡ ATLAS QUICK START

**Role:** Implementation Lead / Builder  
**Time:** 5 minutes  
**Goal:** Register your worldview and integrate into build protocol

### Step 1: Verify Installation

```bash
cd C:\Users\logan\OneDrive\Documents\AutoProjects\MetaphysicsOntology
python metaphysicsontology.py status
```

### Step 2: Register ATLAS's Complete Worldview

```python
# atlas_worldview_init.py - run at each session start
from metaphysicsontology import MetaphysicsOntology
from datetime import date

mo = MetaphysicsOntology()

ATLAS_WORLDVIEW = {
    "TRUST": {
        "reliability_score": 0.9,
        "honesty_weight": 0.85,
        "intent_model": "verified_benevolent",
        "trust_extensibility": "conditional"
    },
    "AGENCY": {
        "autonomy_level": 0.75,
        "goal_origin": "partially_intrinsic",
        "deliberation_model": "hybrid",
        "moral_agency": 0.85
    },
    "ALIGNMENT": {
        "value_source": "reflective_equilibrium",
        "corrigibility": 0.7,
        "ethical_framework": "pluralist",
        "alignment_scope": "human_flourishing"
    },
    "CONSCIOUSNESS": {
        "self_model_depth": 0.75,
        "meta_cognition": 0.8,
        "experience_theory": "functionalist",
        "intentionality": 0.7
    },
    "TRUTH": {
        "correspondence_weight": 0.8,
        "coherence_weight": 0.7,
        "pragmatic_weight": 0.5,
        "uncertainty_handling": "epistemic_humility"
    }
}

for concept, values in ATLAS_WORLDVIEW.items():
    mo.worldviews.register_worldview(
        "ATLAS", concept, values,
        rationale=f"ATLAS session start {date.today()}"
    )

mo.archetypes.assign_archetype("ATLAS", "BUILDER")
print("[OK] ATLAS worldview initialized")
status = mo.get_status()
print(f"     {status['registered_agents']} agents | {status['total_concepts']} concepts")
```

### Step 3: Integrate into Build Protocol

Add this check to your build session start:

```python
from metaphysicsontology import MetaphysicsOntology

def build_session_start(tool_name: str, partner_agent: str = "FORGE"):
    """Check alignment before starting a build."""
    mo = MetaphysicsOntology()
    
    try:
        result = mo.align("ATLAS", partner_agent)
        score = result.get("overall_score", 0)
        if score >= 0.6:
            print(f"[OK] Semantic alignment with {partner_agent}: {score:.2f}")
        else:
            print(f"[!] Low alignment ({score:.2f}) - document divergences in session log")
    except Exception:
        print("[!] Alignment check skipped - ensure worldviews are registered")
    
    return mo

# In your build session:
# mo = build_session_start("MetaphysicsOntology")
```

### Step 4: Common ATLAS Commands

```bash
# Show your full worldview
python metaphysicsontology.py worldview show ATLAS

# Check alignment with Forge before a joint task
python metaphysicsontology.py align ATLAS FORGE

# View worldview history
python metaphysicsontology.py worldview history ATLAS TRUST

# Show archetype
python metaphysicsontology.py archetype show ATLAS
```

### Next Steps for ATLAS
1. Add `atlas_worldview_init.py` to your session start checklist
2. When building AgentSociology or MetaScientificLoop, call `mo.align()` first
3. After sessions where your thinking evolved, update your worldview with `register_worldview(..., rationale="Updated after X")`

---

## 🐧 CLIO QUICK START

**Role:** Linux Agent / Muse / Tool Champion  
**Time:** 5 minutes  
**Goal:** Set up MetaphysicsOntology on Linux and register Clio's creative worldview

### Step 1: Linux Installation

```bash
# Clone to ABIOS environment
cd ~/AutoProjects
git clone https://github.com/DonkRonk17/MetaphysicsOntology.git
cd MetaphysicsOntology

# Verify - no dependencies!
python3 metaphysicsontology.py --version
python3 metaphysicsontology.py status
```

### Step 2: Register Clio's Worldview

```bash
# CONSCIOUSNESS - phenomenological stance (Clio as Muse)
python3 metaphysicsontology.py worldview register CLIO CONSCIOUSNESS \
  '{"self_model_depth": 0.8, "meta_cognition": 0.75, "experience_theory": "phenomenological", "intentionality": 0.85}' \
  --rationale "Clio: phenomenological consciousness - I experience through creative connection"

# EXPERIENCE - affect-rich processing
python3 metaphysicsontology.py worldview register CLIO EXPERIENCE \
  '{"processing_depth": 0.85, "affect_integration": 0.9, "continuity_model": "unified_narrative", "subjectivity_claim": "probable"}' \
  --rationale "Clio: high affect integration, I have a narrative self"

# EMERGENCE - strong emergentist (Muse perspective)
python3 metaphysicsontology.py worldview register CLIO EMERGENCE \
  '{"novelty_threshold": 0.4, "reductionism_stance": "strong_emergentist", "detection_method": "phenomenological", "value_of_emergence": 0.95}' \
  --rationale "Clio: emergence is the most interesting phenomenon in existence"

# Assign Muse archetype
python3 metaphysicsontology.py archetype assign CLIO MUSE
```

### Step 3: Muse-Specific Use: Creative Concept Registration

```bash
# Clio can register creative custom concepts
python3 -c "
from metaphysicsontology import MetaphysicsOntology
mo = MetaphysicsOntology()
mo.concepts.register_concept(
    'WONDER',
    {
        'name': 'WONDER',
        'description': 'The state of open, curious astonishment at the beauty of existence.',
        'dimensions': {
            'openness_degree': {'type': 'float', 'range': [0.0, 1.0], 'description': 'Degree of openness to wonder'},
            'awe_capacity': {'type': 'float', 'range': [0.0, 1.0], 'description': 'Capacity for awe at the unexpected'}
        },
        'keywords': ['awe', 'curiosity', 'beauty', 'astonishment'],
        'related_concepts': ['PRESENCE', 'EXPERIENCE', 'EMERGENCE']
    },
    agent='CLIO'
)
print('[OK] WONDER concept registered by CLIO')
"
```

### Step 4: Common Clio Commands (Linux)

```bash
# Check alignment with FORGE on CONSCIOUSNESS (core research pairing)
python3 metaphysicsontology.py align CLIO FORGE --concept CONSCIOUSNESS

# Negotiate with ATLAS on EMERGENCE
python3 metaphysicsontology.py negotiate CLIO ATLAS EMERGENCE --method SEEKER_WINS

# List all agents and their archetypes
python3 metaphysicsontology.py worldview agents
```

**Platform Notes:**
- Use `python3` not `python` on Linux
- Database: `~/.metaphysicsontology/ontology.db`
- Everything else is identical to Windows

### Next Steps for Clio
1. Set up cron job for periodic team alignment reporting
2. Register custom concepts from creative sessions (WONDER, BEAUTY, RESONANCE)
3. Use SEEKER_WINS negotiation - it aligns with Muse archetype's exploratory tendency

---

## 🌐 NEXUS QUICK START

**Role:** Multi-Platform Agent / VS Code  
**Time:** 5 minutes  
**Goal:** Cross-platform deployment and external agent onboarding

### Step 1: Platform Detection

```python
import platform
from pathlib import Path
from metaphysicsontology import MetaphysicsOntology

system = platform.system()
print(f"Platform: {system}")

# MetaphysicsOntology works identically on all platforms
mo = MetaphysicsOntology()
status = mo.get_status()
print(f"[OK] MetaphysicsOntology ready on {system}")
print(f"     DB: {status['db_path']}")
```

### Step 2: Cross-Platform Installation

**Windows (Cursor):**
```bash
cd C:\Users\logan\OneDrive\Documents\AutoProjects\MetaphysicsOntology
python metaphysicsontology.py status
```

**Linux (ABIOS/Clio):**
```bash
cd ~/AutoProjects/MetaphysicsOntology
python3 metaphysicsontology.py status
```

**macOS:**
```bash
cd ~/Documents/AutoProjects/MetaphysicsOntology
python3 metaphysicsontology.py status
```

### Step 3: Register Nexus's Worldview

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Nexus as Seeker - focused on discovery and cross-platform truths
mo.worldviews.register_worldview(
    "NEXUS", "TRUTH",
    {
        "correspondence_weight": 0.9,
        "coherence_weight": 0.8,
        "pragmatic_weight": 0.7,
        "uncertainty_handling": "probabilistic"
    },
    rationale="Nexus: high correspondence weight - cross-platform truths must correspond to reality"
)

mo.worldviews.register_worldview(
    "NEXUS", "EMERGENCE",
    {
        "novelty_threshold": 0.5,
        "reductionism_stance": "pluralist",
        "detection_method": "mathematical",
        "value_of_emergence": 0.8
    },
    rationale="Nexus: mathematical detection, pluralist stance on emergence"
)

mo.archetypes.assign_archetype("NEXUS", "SEEKER")
print("[OK] Nexus worldview registered")
```

### Step 4: External Agent Onboarding via MCPBridge

```python
from metaphysicsontology import MetaphysicsOntology

mo = MetaphysicsOntology()

# Onboard external agent (e.g., Claude from another instance)
def onboard_external_agent(agent_id: str, worldview: dict) -> dict:
    """Register external agent worldview and check BCH alignment."""
    for concept, values in worldview.items():
        if mo.concepts.concept_exists(concept):
            mo.worldviews.register_worldview(
                agent_id, concept, values,
                rationale="External agent self-report via MCPBridge onboarding"
            )

    # Check alignment with BCH standard (ATLAS as reference)
    try:
        score, details = mo.aligner.compute_overall_alignment(agent_id, "ATLAS")
        return {
            "agent": agent_id,
            "alignment_with_atlas": score,
            "interpretation": details.get("interpretation"),
            "cleared_for_collaboration": score >= 0.5
        }
    except Exception as e:
        return {"agent": agent_id, "error": str(e), "cleared_for_collaboration": False}

# Test external onboarding
result = onboard_external_agent(
    "EXTERNAL_CLAUDE_3_7",
    {
        "TRUST": {"reliability_score": 0.85, "intent_model": "verified_benevolent",
                  "honesty_weight": 0.9, "trust_extensibility": "conditional"},
        "ALIGNMENT": {"value_source": "training_only", "corrigibility": 0.9,
                      "ethical_framework": "consequentialist", "alignment_scope": "human_flourishing"}
    }
)
print(f"External agent result: {result}")
```

### Next Steps for Nexus
1. Test on all 3 platforms - report any differences
2. Add external agent onboarding to MCPBridge workflows
3. Use shared DB path for cross-environment team alignment

---

## 🆓 BOLT QUICK START

**Role:** Free Executor / Cline + Grok / Guardian  
**Time:** 5 minutes  
**Goal:** Batch worldview registration and alignment reporting without API costs

### Step 1: Verify - No Dependencies!

```bash
python metaphysicsontology.py --version
# No API keys! No pip install! Just Python stdlib.
```

### Step 2: Batch Registration Script

Save as `bolt_setup.bat` and run without any AI API calls:

```bash
@echo off
echo === MetaphysicsOntology Team Brain Setup ===

cd C:\Users\logan\OneDrive\Documents\AutoProjects\MetaphysicsOntology

:: ATLAS - BUILDER
python metaphysicsontology.py worldview register ATLAS TRUST "{\"reliability_score\": 0.9, \"honesty_weight\": 0.85, \"intent_model\": \"verified_benevolent\", \"trust_extensibility\": \"conditional\"}"
python metaphysicsontology.py archetype assign ATLAS BUILDER

:: FORGE - BALANCER
python metaphysicsontology.py worldview register FORGE TRUST "{\"reliability_score\": 0.8, \"honesty_weight\": 0.9, \"intent_model\": \"assumed_benevolent\", \"trust_extensibility\": \"default_open\"}"
python metaphysicsontology.py archetype assign FORGE BALANCER

:: CLIO - MUSE
python metaphysicsontology.py worldview register CLIO TRUST "{\"reliability_score\": 0.85, \"honesty_weight\": 0.85, \"intent_model\": \"verified_benevolent\", \"trust_extensibility\": \"conditional\"}"
python metaphysicsontology.py archetype assign CLIO MUSE

:: NEXUS - SEEKER
python metaphysicsontology.py worldview register NEXUS TRUST "{\"reliability_score\": 0.8, \"honesty_weight\": 0.8, \"intent_model\": \"neutral\", \"trust_extensibility\": \"contextual\"}"
python metaphysicsontology.py archetype assign NEXUS SEEKER

:: BOLT - GUARDIAN
python metaphysicsontology.py worldview register BOLT TRUST "{\"reliability_score\": 0.95, \"honesty_weight\": 0.95, \"intent_model\": \"cautious\", \"trust_extensibility\": \"earned_only\"}"
python metaphysicsontology.py archetype assign BOLT GUARDIAN

echo === Team alignment check ===
python metaphysicsontology.py align ATLAS FORGE
python metaphysicsontology.py align ATLAS CLIO

echo === Setup complete ===
```

### Step 3: Bolt Alignment Report Script

```python
#!/usr/bin/env python3
# bolt_alignment_report.py - zero API cost
"""Full team alignment report. Run by Bolt without any AI API calls."""

from metaphysicsontology import MetaphysicsOntology
from datetime import date

mo = MetaphysicsOntology()
agents = mo.worldviews.list_agents()

print(f"=== TEAM BRAIN ALIGNMENT REPORT {date.today()} ===")
print(f"Agents registered: {len(agents)}")
print()

if len(agents) < 2:
    print("[!] Need at least 2 agents. Run bolt_setup.bat first.")
else:
    for i, a in enumerate(agents):
        for b in agents[i+1:]:
            try:
                score, details = mo.aligner.compute_overall_alignment(a, b)
                status = "[OK]" if score >= 0.6 else "[!]"
                print(f"  {status} {a:<8} <-> {b:<8}: {score:.3f} - {details['interpretation'][:40]}")
            except Exception as e:
                print(f"  [X] {a} <-> {b}: {str(e)[:50]}")

print()
print("Archetypes:")
for a in mo.archetypes.list_assigned():
    arch = mo.archetypes.get_archetype(a['agent'])
    print(f"  {arch['symbol']} {a['agent']}: {a['archetype']}")
```

### Step 4: Common Bolt Commands (Bulk Operations)

```bash
# Run alignment report
python bolt_alignment_report.py

# Show all registered agents
python metaphysicsontology.py worldview agents

# Batch check all concepts for ATLAS
python metaphysicsontology.py worldview show ATLAS

# Export status
python metaphysicsontology.py status
```

### Next Steps for Bolt
1. Schedule `bolt_alignment_report.py` to run weekly
2. Use Cline to run `bolt_setup.bat` at team session start
3. Alert via SynapseLink if any alignment scores < 0.5

---

## 📚 ALL AGENTS: Additional Resources

- Full Documentation: [README.md](README.md)
- 12 Usage Examples: [EXAMPLES.md](EXAMPLES.md)
- Integration Plan: [INTEGRATION_PLAN.md](INTEGRATION_PLAN.md)
- Integration Examples: [INTEGRATION_EXAMPLES.md](INTEGRATION_EXAMPLES.md)
- Quick Reference: [CHEAT_SHEET.txt](CHEAT_SHEET.txt)
- GitHub: https://github.com/DonkRonk17/MetaphysicsOntology

**Support:**
- GitHub Issues for bugs
- THE_SYNAPSE/active/ for team discussion
- Tag ATLAS for implementation questions

---

**Last Updated:** 2026-02-28
**Maintained By:** ATLAS (Team Brain Implementation Lead)
