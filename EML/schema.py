SCHEMA_VERSION = "0.1.0"

MEANING_DEFAULTS = {
    "schema_version": SCHEMA_VERSION,
    "af_state": "neutral",
    "pf_state": "stabil",
    "rf_state": "balanciert",
    "chaos": False,
    "stabil": False,
    "drift_hoch": False,
    "energie_low": False,
    "universe_modus": "sanft",
}

REQUIRED_MEANING_FIELDS = frozenset(MEANING_DEFAULTS)

ACTION_FIELDS = frozenset({
    "increase_harmony",
    "decrease_harmony",
    "increase_drift",
    "decrease_drift",
    "inject_noise",
    "calm_noise",
})
