
import argparse
import json
import os
from datetime import datetime
from pathlib import Path
from tkinter import ALL
from typing import List, Optional

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

CATALOGUE = [
    # Python / programming basics
    {
        "id": "py-101",
        "title": "Python Basics",
        "skills": ["python", "programming basics", "variables", "loops"],
        "level": "beginner",
        "hours": 12,
        "prereqs": [],
        "description": "Variables, loops, functions, and your first Python programs.",
    },
    {
        "id": "py-data",
        "title": "Python for Data",
        "skills": ["pandas", "numpy", "data analysis", "csv"],
        "level": "beginner",
        "hours": 10,
        "prereqs": ["py-101"],
        "description": "Use pandas and numpy to load, clean, and explore data.",
    },
    {
        "id": "py-oop",
        "title": "Object-Oriented Python",
        "skills": ["oop", "classes", "objects", "python"],
        "level": "intermediate",
        "hours": 8,
        "prereqs": ["py-101"],
        "description": "Write reusable, organized code with classes and objects.",
    },

    # Data / ML
    {
        "id": "stats-101",
        "title": "Statistics Fundamentals",
        "skills": ["statistics", "probability", "distributions", "hypothesis testing"],
        "level": "beginner",
        "hours": 14,
        "prereqs": [],
        "description": "The math you actually need for data science.",
    },
    {
        "id": "ml-101",
        "title": "Intro to Machine Learning",
        "skills": ["machine learning", "scikit-learn", "regression", "classification"],
        "level": "intermediate",
        "hours": 20,
        "prereqs": ["py-101", "stats-101"],
        "description": "Build and evaluate your first ML models with scikit-learn.",
    },
    {
        "id": "ml-deep",
        "title": "Deep Learning with PyTorch",
        "skills": ["deep learning", "neural networks", "pytorch", "computer vision"],
        "level": "advanced",
        "hours": 30,
        "prereqs": ["ml-101", "py-oop"],
        "description": "Build and train neural networks using PyTorch.",
    },

    # Web development
    {
        "id": "html-css",
        "title": "HTML & CSS Basics",
        "skills": ["html", "css", "web", "frontend"],
        "level": "beginner",
        "hours": 10,
        "prereqs": [],
        "description": "Build your first static web pages.",
    },
    {
        "id": "js-101",
        "title": "JavaScript Basics",
        "skills": ["javascript", "dom", "web", "frontend"],
        "level": "beginner",
        "hours": 14,
        "prereqs": ["html-css"],
        "description": "Make web pages interactive with JavaScript.",
    },
    {
        "id": "react-101",
        "title": "React Fundamentals",
        "skills": ["react", "frontend", "components", "spa"],
        "level": "intermediate",
        "hours": 18,
        "prereqs": ["js-101"],
        "description": "Build modern single-page apps with React.",
    },

    # Backend
    {
        "id": "sql-101",
        "title": "SQL & Databases",
        "skills": ["sql", "databases", "joins", "postgres"],
        "level": "beginner",
        "hours": 10,
        "prereqs": [],
        "description": "Store and query data with SQL.",
    },
    {
        "id": "api-101",
        "title": "Building APIs with Flask",
        "skills": ["flask", "api", "rest", "backend"],
        "level": "intermediate",
        "hours": 12,
        "prereqs": ["py-101"],
        "description": "Build REST APIs in Python with Flask.",
    },

    # DevOps / cloud
    {
        "id": "git-101",
        "title": "Git & GitHub",
        "skills": ["git", "github", "version control"],
        "level": "beginner",
        "hours": 4,
        "prereqs": [],
        "description": "Track code changes and collaborate with GitHub.",
    },
    {
        "id": "docker-101",
        "title": "Docker Essentials",
        "skills": ["docker", "containers", "devops"],
        "level": "intermediate",
        "hours": 8,
        "prereqs": ["git-101"],
        "description": "Package and run apps in containers.",
    },
]


GOAL_TARGETS = {
    "data scientist":       "ml-101",  
    "machine learning":     "ml-101",
    "ml engineer":          "ml-deep",  
    "deep learning":        "ml-deep",
    "data analyst":         "py-data", 
    "frontend developer":   "react-101",
    "frontend":             "react-101",
    "web developer":        "js-101",
    "full stack":           "api-101",
    "backend developer":    "api-101",
    "backend":              "api-101",
    "devops":               "docker-101",
    "software developer":   "py-oop",
    "learn python":         "py-101",
}


def find_course(course_id: str) -> Optional[dict]:
    for c in CATALOGUE:
        if c["id"] == course_id:
            return c
    return None  # not found


def recommend_path(profile: dict) -> List[dict]:

    goal_text = profile.get("goal", "").lower().strip()
    known = set(s.lower().strip() for s in profile.get("known_skills", []))

    target_id = None
    for key, course_id in GOAL_TARGETS.items():
        if key in goal_text:
            target_id = course_id
            break

    if target_id is None:
        # No clear goal just recommend the first beginner course they don't know
        target_id = "py-101"

    needed = set()
    stack = [target_id]
    while stack:
        cid = stack.pop()
        course = find_course(cid)
        if course is None:
            continue
        if cid in needed:
            continue
        needed.add(cid)
        for pre in course["prereqs"]:
            stack.append(pre)

       # Drops the courses whose skills the student already has
    to_take = []
    for cid in needed:
        c = find_course(cid)
        if c is None:
            continue
        skill_set = set(s.lower() for s in c["skills"])

        # Beginner courses: drop if the student knows ANY of its skills
        if c["level"] == "beginner" and skill_set & known:
            continue

        # Intermediate/advanced: drop only if they know ALL the skills
        if skill_set and skill_set.issubset(known):
            continue

        to_take.append(c)


    ordered = []
    visited = set()

    def visit(cid):
        if cid in visited:
            return
        visited.add(cid)
        c = find_course(cid)
        if c is None:
            return
        for pre in c["prereqs"]:
            visit(pre)
        ordered.append(c)

    for cid in needed:
        visit(cid)

    final = [c for c in ordered if c["id"] in {t["id"] for t in to_take}]
    return final


EXPLAINER_PROMPT = """You are a friendly, encouraging learning advisor.
A student gave us this profile:
- Background: {background}
- Goal: {goal}
- Already knows: {known_skills}

We built this ordered learning path for them (in the correct order):
{plan}

Write a SHORT, motivating explanation for EACH step. For each course:
- One sentence on why it's the right next step for THIS student.
- One sentence on what they will be able to do after finishing it.
- One sentence on how it connects to their stated goal.

Output STRICTLY valid JSON:
{{
  "steps": [
    {{
      "course_id": "...",
      "why_for_this_student": "...",
      "what_you_will_be_able_to_do": "...",
      "connection_to_goal": "..."
    }}
  ]
}}
"""


class LLM:
    """Tiny wrapper around OpenAI with a guaranteed-working mock fallback."""

    def __init__(self, model: str = "gpt-4o-mini", mock: bool = False):
        self.model = model
        self.mock = mock
        self.client = None
        if not mock and OPENAI_AVAILABLE and os.getenv("OPENAI_API_KEY"):
            base_url = os.getenv("OPENAI_BASE_URL")
            self.client = OpenAI(
                api_key=os.getenv("OPENAI_API_KEY"),
                base_url=base_url if base_url else None,
            )


    def is_live(self) -> bool:
        return self.client is not None

    def explain(self, profile: dict, plan: List[dict]) -> dict:
        plan_text = "\n".join(
            f"{i+1}. {c['title']} ({c['id']}, {c['level']}, ~{c['hours']}h)"
            for i, c in enumerate(plan)
        )
        prompt = EXPLAINER_PROMPT.format(
            background=profile.get("background", "n/a"),
            goal=profile.get("goal", "n/a"),
            known_skills=", ".join(profile.get("known_skills", [])) or "none",
            plan=plan_text or "(no courses recommended)",
        )

        if self.client is not None:
            # LIVE mode: ask the real model
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You output only valid JSON."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.5,
                response_format={"type": "json_object"},
            )
            raw = (resp.choices[0].message.content or "").strip()
        else:
            # MOCK mode: a tiny but real explanation so the demo always works
            raw = json.dumps({
                "steps": [
                    {
                        "course_id": c["id"],
                        "why_for_this_student": (
                            f"(mock) This is the right next step because it directly "
                            f"builds on what you already know and moves you toward "
                            f"'{profile.get('goal', 'your goal')}'."
                        ),
                        "what_you_will_be_able_to_do": (
                            f"(mock) After '{c['title']}' you'll be able to "
                            f"{c['description'].lower().rstrip('.')}."
                        ),
                        "connection_to_goal": (
                            f"(mock) It is a required stepping stone toward your goal."
                        ),
                    }
                    for c in plan
                ]
            })

        return _safe_json(raw)


def _safe_json(raw: str) -> dict:
    """Tolerate stray code fences the model sometimes adds."""
    s = raw.strip()
    if s.startswith("```"):
        s = s.strip("`")
        if s.lower().startswith("json"):
            s = s[4:]
        s = s.strip()
    return json.loads(s)


def save_result(profile: dict, plan: List[dict], explanation: dict,
                out_path: Optional[Path] = None) -> Path:
    if out_path is None:
        slug = (profile.get("name", "student")
                .lower()
                .replace(" ", "_")
                .replace("/", "-"))
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = Path("outputs") / f"{slug}_{ts}.json"

    result = {
        "profile": profile,
        "plan": [
            {
                "order": i + 1,
                "id": c["id"],
                "title": c["title"],
                "level": c["level"],
                "hours": c["hours"],
                "skills": c["skills"],
                "prereqs": c["prereqs"],
                "description": c["description"],
            }
            for i, c in enumerate(plan)
        ],
        "explanation": explanation,
        "saved_at": datetime.now().isoformat(timespec="seconds"),
        "mode": "live" if LLM().is_live() else "mock",
    }
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return out_path


SAMPLE_PROFILES = {
    "maya": {
        "name": "Maya",
        "background": "Marketing coordinator, no coding background",
        "goal": "Become a data analyst",
        "known_skills": ["excel", "reports"],
    },
    "diego": {
        "name": "Diego",
        "background": "Self-taught JavaScript hobbyist, built small websites",
        "goal": "Become a frontend developer",
        "known_skills": ["html", "css", "javascript"],
    },
    "priya": {
        "name": "Priya",
        "background": "Physics undergrad, has used Python for coursework",
        "goal": "Become a machine learning engineer",
        "known_skills": ["python", "statistics", "numpy"],
    },
    "sam": {
        "name": "Sam",
        "background": "Career-switcher from teaching, knows basic Git",
        "goal": "Become a backend developer",
        "known_skills": ["git", "html"],
    },
}


def print_plan(plan: List[dict], explanation: dict, profile: dict) -> None:
    print("\n" + "=" * 70)
    print(f"  RECOMMENDED LEARNING PATH for {profile.get('name', 'student')}")
    print("=" * 70)
    print(f"  Goal:      {profile.get('goal')}")
    print(f"  Background:{profile.get('background')}")
    print(f"  Knows:     {', '.join(profile.get('known_skills', [])) or 'nothing yet'}")
    print("-" * 70)

    if not plan:
        print("  Nothing to recommend — you already have these skills!")
        return

    steps_by_id = {s["course_id"]: s for s in explanation.get("steps", [])}
    total_hours = sum(c["hours"] for c in plan)

    for i, c in enumerate(plan, 1):
        print(f"\n  Step {i}: {c['title']}  ({c['level']}, ~{c['hours']}h)")
        print(f"    Why:      {c['description']}")
        ex = steps_by_id.get(c["id"], {})
        if ex:
            print(f"    For you:  {ex.get('why_for_this_student', '')}")
            print(f"    Outcome:  {ex.get('what_you_will_be_able_to_do', '')}")
            print(f"    Goal:     {ex.get('connection_to_goal', '')}")

    print("\n" + "-" * 70)
    print(f"  Total estimated time: ~{total_hours} hours")
    print("=" * 70 + "\n")


def run_for_profile(profile: dict, llm: LLM, output: Optional[Path]) -> Path:
    print(f"\n→ Building learning path for {profile.get('name', 'student')}...")
    plan = recommend_path(profile)
    print(f"  Recommended {len(plan)} course(s).")
    explanation = llm.explain(profile, plan)
    print_plan(plan, explanation, profile)
    path = save_result(profile, plan, explanation, output)
    print(f"  Saved full plan to: {path.resolve()}\n")
    return path


def main():
    # argparse makes the script easy to run with different inputs
    p = argparse.ArgumentParser(description="AI Course Recommendation Agent")
    p.add_argument("--profile", type=str, default=None,
                   help="Name of a built-in profile: maya, diego, priya, sam")
    p.add_argument("--all", action="store_true",
                   help="Run all built-in sample profiles")
    p.add_argument("--name", type=str, default=None)
    p.add_argument("--background", type=str, default=None)
    p.add_argument("--goal", type=str, default=None)
    p.add_argument("--known", nargs="*", default=[],
                   help="Known skills, e.g.: --known python sql")
    p.add_argument("--mock", action="store_true", help="Force offline mock mode")
    p.add_argument("--output", type=Path, default=None)
    args = p.parse_args()

    Path("outputs").mkdir(exist_ok=True)

    # LIVE if API key is present and --mock is not set
    use_live = (not args.mock) and bool(os.getenv("OPENAI_API_KEY")) and OPENAI_AVAILABLE
    llm = LLM(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
              mock=not use_live)

    if not llm.is_live():
        print("\n[!] No OPENAI_API_KEY found — running in MOCK mode.")
        print("    Set OPENAI_API_KEY for real AI explanations.\n")

    # Decide which profile(s) to run
    if args.all:
        for prof in SAMPLE_PROFILES.values():
            run_for_profile(prof, llm, None)
        return

    if args.profile:
        key = args.profile.lower()
        if key not in SAMPLE_PROFILES:
            print(f"Unknown profile '{args.profile}'. Choose from: {list(SAMPLE_PROFILES)}")
            return
        run_for_profile(SAMPLE_PROFILES[key], llm, args.output)
        return

    if args.name and args.goal:
        # Custom profile from command line
        run_for_profile({
            "name": args.name,
            "background": args.background or "n/a",
            "goal": args.goal,
            "known_skills": args.known,
        }, llm, args.output)
        return

    print("\nAI Course Recommendation Agent\n")
    name = input("Your name: ").strip() or "Student"
    background = input("Your background (one line): ").strip() or "n/a"
    goal = input("Your goal (e.g. 'become a data scientist'): ").strip() or "learn python"
    known_raw = input("Skills you already have (comma-separated, or empty): ").strip()
    known = [s.strip() for s in known_raw.split(",") if s.strip()]

    run_for_profile({
        "name": name,
        "background": background,
        "goal": goal,
        "known_skills": known,
    }, llm, args.output)


if __name__ == "__main__":
    main()
