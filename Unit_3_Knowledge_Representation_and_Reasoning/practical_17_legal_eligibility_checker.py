#!/usr/bin/env python3
"""Unit 3 - Practical 17: Rule-Based Legal Eligibility Checker (Voting, Driving, Employment)."""

QUALIFICATION_RANK = {
    "none": 0,
    "middle_school": 1,
    "high_school": 2,
    "diploma": 3,
    "bachelors": 4,
    "masters": 5,
}


def evaluate_eligibility(person: dict) -> dict[str, tuple[bool, str]]:
    """Evaluate voting, driving, and skilled-employment eligibility via rule-based reasoning."""
    age = int(person.get("age", 0))
    citizen = bool(person.get("citizen", False))
    voter_id = bool(person.get("voter_id", False))
    learner_passed = bool(person.get("learner_test_passed", False))
    medically_fit = bool(person.get("medically_fit", False))
    qual = str(person.get("qualification", "none")).lower()
    criminal_record = bool(person.get("criminal_record", False))

    results: dict[str, tuple[bool, str]] = {}

    # Rule Set 1: Voting Eligibility
    if age >= 18 and citizen and voter_id:
        results["voting"] = (True, "Eligible: Citizen aged >= 18 with valid Voter ID.")
    else:
        reasons = []
        if age < 18:
            reasons.append("age < 18")
        if not citizen:
            reasons.append("non-citizen")
        if not voter_id:
            reasons.append("missing Voter ID")
        results["voting"] = (False, f"Ineligible ({', '.join(reasons)}).")

    # Rule Set 2: Permanent Driving License Eligibility
    if age >= 18 and learner_passed and medically_fit:
        results["driving"] = (True, "Eligible: Aged >= 18, medically fit, passed learner test.")
    else:
        reasons = []
        if age < 18:
            reasons.append("age < 18")
        if not learner_passed:
            reasons.append("learner test not passed")
        if not medically_fit:
            reasons.append("medical fitness required")
        results["driving"] = (False, f"Ineligible ({', '.join(reasons)}).")

    # Rule Set 3: Full-Time Technical Employment Eligibility
    qual_ok = QUALIFICATION_RANK.get(qual, 0) >= QUALIFICATION_RANK["high_school"]
    if 18 <= age <= 60 and qual_ok and not criminal_record:
        results["employment"] = (
            True,
            f"Eligible: Working age ({age}), qualification='{qual}', clean record.",
        )
    else:
        reasons = []
        if age < 18 or age > 60:
            reasons.append("age outside 18..60")
        if not qual_ok:
            reasons.append("minimum high_school qualification required")
        if criminal_record:
            reasons.append("disqualifying criminal record")
        results["employment"] = (False, f"Ineligible ({', '.join(reasons)}).")

    return results


def main() -> None:
    print("=== Practical 17: Rule-Based Legal Eligibility Checker ===")
    applicants = [
        {
            "name": "Rohan",
            "age": 22,
            "citizen": True,
            "voter_id": True,
            "learner_test_passed": True,
            "medically_fit": True,
            "qualification": "bachelors",
            "criminal_record": False,
        },
        {
            "name": "Kabir",
            "age": 17,
            "citizen": True,
            "voter_id": False,
            "learner_test_passed": True,
            "medically_fit": True,
            "qualification": "high_school",
            "criminal_record": False,
        },
        {
            "name": "Elena",
            "age": 29,
            "citizen": False,
            "voter_id": False,
            "learner_test_passed": False,
            "medically_fit": True,
            "qualification": "masters",
            "criminal_record": False,
        },
    ]

    for app in applicants:
        print(f"\nApplicant: {app['name']} (Age {app['age']})")
        verdicts = evaluate_eligibility(app)
        for domain, (allowed, explanation) in verdicts.items():
            tag = "PASS" if allowed else "DENY"
            print(f"  [{tag}] {domain.capitalize():10s} -> {explanation}")


if __name__ == "__main__":
    main()
