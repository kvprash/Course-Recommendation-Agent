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
