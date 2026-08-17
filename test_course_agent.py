"""Basic tests for the course recommendation agent."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from course_agent import recommend_path, CATALOGUE, GOAL_TARGETS, find_course


def test_catalogue_not_empty():
    assert len(CATALOGUE) >= 10, "Catalogue should have at least 10 courses"


def test_all_prereqs_exist():
    """Every prereq id should point to a real course."""
    ids = {c["id"] for c in CATALOGUE}
    for c in CATALOGUE:
        for pre in c["prereqs"]:
            assert pre in ids, f"Course {c['id']} has missing prereq {pre}"


def test_all_goal_targets_exist():
    """Every goal target should point to a real course."""
    ids = {c["id"] for c in CATALOGUE}
    for goal, target in GOAL_TARGETS.items():
        assert target in ids, f"Goal '{goal}' points to missing course {target}"


def test_find_course():
    assert find_course("py-101")["title"] == "Python Basics"
    assert find_course("nonexistent") is None


def test_recommend_path_returns_list():
    """A basic profile should produce an ordered list of courses."""
    profile = {
        "name": "Test",
        "background": "Beginner",
        "goal": "data scientist",
        "known_skills": [],
    }
    plan = recommend_path(profile)
    assert isinstance(plan, list)
    assert len(plan) > 0


def test_recommend_path_drops_known_skills():
    """If a student already knows a beginner skill, that beginner course should be dropped."""
    profile = {
        "name": "Test",
        "background": "Knows Python",
        "goal": "data analyst",
        "known_skills": ["python", "pandas"],
    }
    plan = recommend_path(profile)
    course_ids = [c["id"] for c in plan]
    # py-data should be dropped because student knows python + pandas
    assert "py-data" not in course_ids


def test_recommend_path_respects_ml_engineer_goal():
    """Goal 'ml engineer' should end with deep learning."""
    profile = {
        "name": "Test",
        "background": "Test",
        "goal": "ml engineer",
        "known_skills": [],
    }
    plan = recommend_path(profile)
    assert plan[-1]["id"] == "ml-deep", "ml engineer goal should end with deep learning"


def test_recommend_path_frontend_goal():
    """Goal 'frontend developer' should include react."""
    profile = {
        "name": "Test",
        "background": "Test",
        "goal": "frontend developer",
        "known_skills": [],
    }
    plan = recommend_path(profile)
    course_ids = [c["id"] for c in plan]
    assert "react-101" in course_ids


if __name__ == "__main__":
    test_catalogue_not_empty()
    test_all_prereqs_exist()
    test_all_goal_targets_exist()
    test_find_course()
    test_recommend_path_returns_list()
    test_recommend_path_drops_known_skills()
    test_recommend_path_respects_ml_engineer_goal()
    test_recommend_path_frontend_goal()
    print("✓ All tests passed!")
