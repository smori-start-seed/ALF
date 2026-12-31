# ALF

Artificial Life Framework — the language and interpretation layer between
the [Colorverse](../Colorverse) simulation (the world) and
[Urasil_light](../Urasil_light) (the pulse).

## What it is

A **verb-based API layer** (EML — Emergent Modulation Layer) that translates
between an agent system and a simulation world. Three layers:

1. **world_view** — read the world state (no permission needed)
2. **meaning** — interpret what the state means
3. **operators** — act on the world (requires consent via the Gate)

## Verbs

Defined in `EML/verben.py`. Called as `fuehre(engine, "verb")`.

| Verb | Type | Effect |
|------|------|--------|
| `resonate` | Sense (no gate) | Read and interpret world state |
| `pulse` | Sense (no gate) | Read af/pf/rf frequency signals |
| `root` | Sense (no gate) | Read hardware fingerprint |
| `song` | Sense (no gate) | Narrate step count, cell count, harmony |
| `himmel` | Sense (no gate) | Read the shared archive |
| `farbe` | Sense (no gate) | Output world state as ANSI color + audio chord |
| `spark` | Act (via Gate) | Add a disturbance impulse |
| `flow` | Act (via Gate) | Reduce friction/drift |
| `symbiosis` | Constitution | Check if consent stands |

## The Gate

Every "act" verb passes through a 5-step sequence (defined in `EML/EML.md`):

1. **Consent** — check ledger for prior approval
2. **Shadow run** — simulate the world before/after, veto if harmony degrades
3. **Clamp** — clamp all values to 0..1
4. **Act** — apply the change
5. **Log** — write to gate log

## Modules

| Module | Purpose |
|--------|---------|
| `EML/world_view.py` | Read world state, hulls, archive |
| `EML/meaning.py` | Interpret state, produce judgments |
| `EML/operators.py` | The gate: consent, clamp, shadow run, act, log |
| `EML/verben.py` | Verb definitions and `fuehre()` dispatcher |
| `EML/grammatik.py` | Grammar from orbital geometry |
| `EML/begriffe.py` | Nouns: words carried by hulls |
| `EML/absatz.py` | Programs stored in the world |
| `EML/EML.md` | Normative language specification |

## Running

```bash
# Requires Colorverse as a sibling clone
python3 alf_main.py
```

## Honest assessment

EML is a structured API with a consent framework — not a natural language,
not a programming language, not AI. It is a thin translation layer with
interesting safety properties (consent-gated actions, shadow simulation).
