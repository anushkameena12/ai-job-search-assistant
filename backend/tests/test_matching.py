
from types import SimpleNamespace

from app.services.matching import calculate_match, compare_skills


def make_candidate():
    return SimpleNamespace(
        skills=["Python", "FastAPI", "PostgreSQL", "JavaScript"],
        preferred_roles=["Python Developer"],
        preferred_locations=["Remote India"],
        experience_summary="B.Tech Data Science student",
    )


def make_analysis():
    return SimpleNamespace(
        required_skills=["Python", "FastAPI", "SQL"],
        preferred_skills=["PostgreSQL", "Docker"],
        role_title="Python Developer Intern",
        role_category="Software Development",
        location="Remote",
        work_arrangement="Remote",
        experience_requirement="0-1 years",
    )


def test_compare_skills():
    matched, missing = compare_skills(
        ["Python", "JavaScript"],
        ["python", "SQL"],
    )

    assert matched == ["python"]
    assert missing == ["SQL"]


def test_calculate_match():
    result = calculate_match(
        make_candidate(),
        make_analysis(),
    )

    assert result["match_score"] == 73
    assert result["matched_required_skills"] == [
        "Python", "FastAPI"
    ]
    assert result["missing_required_skills"] == ["SQL"]
    assert result["matched_preferred_skills"] == ["PostgreSQL"]
    assert result["role_match"] is True
    assert result["location_match"] is True


def test_no_preferred_skills():
    analysis = make_analysis()
    analysis.preferred_skills = []

    result = calculate_match(make_candidate(), analysis)

    assert result["score_breakdown"]["required_skills"] == 50
    assert result["score_breakdown"]["preferred_skills"] == 0


def test_experience_is_not_scored():
    result = calculate_match(make_candidate(), make_analysis())

    assert result["experience_evaluated"] is False
    assert result["experience_requirement"] == "0-1 years"


def test_case_insensitive_skill_matching():
    matched, missing = compare_skills(
        ["PYTHON", "Postgres"],
        ["Python", "PostgreSQL"],
    )

    assert matched == ["Python", "PostgreSQL"]
    assert missing == []
