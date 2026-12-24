#!/usr/bin/env python3
"""Unit 3 - Practical 18: Rule-Based Expert System for Car Fault Diagnosis (IF-THEN Rules)."""

DEFAULT_RULES = [
    {
        "id": "R1",
        "if": {"engine_does_not_crank", "headlights_dim"},
        "then": "low_battery_voltage",
        "advice": "Inspect battery charge and terminal corrosion.",
    },
    {
        "id": "R2",
        "if": {"low_battery_voltage", "battery_age_over_4_years"},
        "then": "fault_dead_battery_replacement_needed",
        "advice": "Replace old 12V battery.",
    },
    {
        "id": "R3",
        "if": {"low_battery_voltage", "battery_warning_light_on"},
        "then": "fault_alternator_charging_failure",
        "advice": "Test alternator output voltage and drive belt.",
    },
    {
        "id": "R4",
        "if": {"engine_cranks_normally", "engine_fails_to_start", "no_fuel_smell"},
        "then": "fault_fuel_pump_or_clogged_filter",
        "advice": "Check fuel pump relay and fuel line pressure.",
    },
    {
        "id": "R5",
        "if": {"temperature_gauge_high", "sweet_smell_under_hood"},
        "then": "fault_coolant_leak",
        "advice": "Inspect radiator hoses, water pump, and coolant level.",
    },
    {
        "id": "R6",
        "if": {"squealing_noise_when_braking", "longer_stopping_distance"},
        "then": "fault_worn_brake_pads",
        "advice": "Replace brake pads and inspect rotors immediately.",
    },
]


def diagnose_faults(
    symptoms: set[str],
    rules: list[dict] | None = None,
) -> tuple[set[str], list[str]]:
    """Run forward chaining over IF-THEN production rules to diagnose faults."""
    active_rules = DEFAULT_RULES if rules is None else rules
    working_memory: set[str] = set(symptoms)
    fired_ids: set[str] = set()
    trace: list[str] = []

    progressed = True
    while progressed:
        progressed = False
        for rule in active_rules:
            rid = rule["id"]
            if rid in fired_ids:
                continue
            if rule["if"].issubset(working_memory):
                fired_ids.add(rid)
                conclusion = rule["then"]
                working_memory.add(conclusion)
                trace.append(
                    f"{rid}: IF {sorted(rule['if'])} THEN {conclusion} | Action: {rule['advice']}"
                )
                progressed = True

    return working_memory, trace


def main() -> None:
    print("=== Practical 18: IF-THEN Expert System for Car Fault Diagnosis ===")
    cases = [
        (
            "Case 1: Morning No-Start",
            {"engine_does_not_crank", "headlights_dim", "battery_age_over_4_years"},
        ),
        (
            "Case 2: Highway Overheating",
            {"temperature_gauge_high", "sweet_smell_under_hood"},
        ),
    ]

    for title, observed in cases:
        print(f"\n{title}")
        print(f"  Observed Symptoms: {sorted(observed)}")
        facts, trace = diagnose_faults(observed)
        faults = sorted(f for f in facts if f.startswith("fault_"))
        print("  Inference Trace:")
        for line in trace:
            print(f"    -> {line}")
        print(f"  Final Diagnosed Fault(s): {faults}")


if __name__ == "__main__":
    main()
