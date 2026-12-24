#!/usr/bin/env python3
"""Unit 3 - Practical 14: University Elective Course Advisory System."""

ELECTIVE_CATALOG = [
    {
        "code": "AI401",
        "title": "Natural Language Processing",
        "interests": {"nlp", "generative_ai", "linguistics"},
        "skills": {"python", "probability", "linear_algebra"},
        "prereqs": {"cs101"},
    },
    {
        "code": "AI402",
        "title": "Computer Vision & Image Understanding",
        "interests": {"computer_vision", "robotics", "deep_learning"},
        "skills": {"python", "linear_algebra", "calculus"},
        "prereqs": {"cs101", "math201"},
    },
    {
        "code": "AI403",
        "title": "Deep Reinforcement Learning",
        "interests": {"reinforcement_learning", "game_ai", "robotics", "deep_learning"},
        "skills": {"python", "probability", "calculus"},
        "prereqs": {"cs101", "math201"},
    },
    {
        "code": "CS404",
        "title": "Knowledge Graphs & Semantic Web",
        "interests": {"knowledge_representation", "nlp", "databases"},
        "skills": {"logic", "python", "graph_theory"},
        "prereqs": {"cs101"},
    },
    {
        "code": "DS405",
        "title": "Responsible AI & Fairness Auditing",
        "interests": {"ai_ethics", "policy", "data_science"},
        "skills": {"statistics", "python"},
        "prereqs": {"cs101"},
    },
]


def recommend_electives(
    interests: set[str],
    skills: set[str],
    completed: set[str],
) -> list[tuple[str, int, str]]:
    """Return ranked (course_label, score, explanation) recommendations."""
    recommendations: list[tuple[str, int, str]] = []

    for course in ELECTIVE_CATALOG:
        if course["code"].lower() in {c.lower() for c in completed}:
            continue
        if not course["prereqs"].issubset({c.lower() for c in completed}):
            continue

        matched_interests = sorted(course["interests"] & interests)
        matched_skills = sorted(course["skills"] & skills)
        score = 3 * len(matched_interests) + 2 * len(matched_skills)

        if score > 0:
            label = f"{course['code']} - {course['title']}"
            reason = (
                f"Matched interests={matched_interests or ['none']}, "
                f"skills={matched_skills or ['none']}"
            )
            recommendations.append((label, score, reason))

    recommendations.sort(key=lambda item: (-item[1], item[0]))
    return recommendations


def main() -> None:
    print("=== Practical 14: University Elective Course Advisory System ===")
    profiles = [
        {
            "student": "Aarav",
            "interests": {"nlp", "deep_learning"},
            "skills": {"python", "linear_algebra"},
            "completed": {"cs101", "math201"},
        },
        {
            "student": "Diya",
            "interests": {"ai_ethics", "knowledge_representation"},
            "skills": {"logic", "statistics"},
            "completed": {"cs101"},
        },
    ]

    for prof in profiles:
        print(f"\nStudent: {prof['student']}")
        print(f"  Interests: {sorted(prof['interests'])} | Skills: {sorted(prof['skills'])}")
        recs = recommend_electives(prof["interests"], prof["skills"], prof["completed"])
        for rank, (course, score, reason) in enumerate(recs, start=1):
            print(f"  {rank}. {course} (Score: {score}) -> {reason}")


if __name__ == "__main__":
    main()
