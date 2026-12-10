
import re


SKILL_ALIASES = {
    "js": "javascript",
    "postgres": "postgresql",
    "node": "node.js",
}


def normalize(value: str) -> str:
    """Normalize text for case-insensitive comparisons."""
    normalized = re.sub(r"\s+", " ", value.strip().lower())
    return SKILL_ALIASES.get(normalized, normalized)


def compare_skills(candidate_skills: list[str], job_skills: list[str]):
    candidate_set = {normalize(skill) for skill in candidate_skills}

    matched = [
        skill for skill in job_skills
        if normalize(skill) in candidate_set
    ]

    missing = [
        skill for skill in job_skills
        if normalize(skill) not in candidate_set
    ]

    return matched, missing


def calculate_match(candidate, analysis, job_location=None):
    required = analysis.required_skills or []
    preferred = analysis.preferred_skills or []

    matched_required, missing_required = compare_skills(
        candidate.skills or [], required
    )

    matched_preferred, _ = compare_skills(
        candidate.skills or [], preferred
    )

    # Redistribute preferred-skill weight when no preferred skills exist.
    required_weight = 75 if not preferred else 60
    preferred_weight = 0 if not preferred else 15

    required_score = (
        len(matched_required) / len(required) * required_weight
        if required else 0
    )

    preferred_score = (
        len(matched_preferred) / len(preferred) * preferred_weight
        if preferred else 0
    )

    role_text = normalize(
        f"{analysis.role_title or ''} {analysis.role_category or ''}"
    )

    role_match = any(
        normalize(role) in role_text
        or role_text in normalize(role)
        for role in (candidate.preferred_roles or [])
        if normalize(role)
    )

    job_location_value = job_location or analysis.location
    work_arrangement = normalize(analysis.work_arrangement or "")

    remote_match = (
        "remote" in work_arrangement
        and any(
            "remote" in normalize(location)
            for location in (candidate.preferred_locations or [])
        )
    )

    location_match = remote_match or (
        bool(job_location_value)
        and any(
            normalize(location) == normalize(job_location_value)
            for location in (candidate.preferred_locations or [])
        )
    )

    role_score = 15 if role_match else 0
    location_score = 10 if location_match else 0

    total_score = min(
      int(required_score + preferred_score + role_score + location_score + 0.5),
    100
)

    return {
        "match_score": min(total_score, 100),
        "matched_required_skills": matched_required,
        "missing_required_skills": missing_required,
        "matched_preferred_skills": matched_preferred,
        "role_match": role_match,
        "location_match": location_match,
        "experience_requirement": analysis.experience_requirement,
        "experience_evaluated": False,
        "score_breakdown": {
            "required_skills": round(required_score),
            "preferred_skills": round(preferred_score),
            "role_alignment": role_score,
            "location_alignment": location_score,
        },
    }
