# AI Course Recommendation Agent

A beginner-friendly AI agent that takes a **student profile** and produces a **personalized, ordered learning path** with a written explanation for every recommended course.

Built for the **24-hour AI Agent Challenge**.

---

## Prerequisites

* **Python 3.9 or higher** ([download here](https://www.python.org/downloads/))
* **pip** (comes with Python)

That's all you need. The `openai` Python library is installed automatically via `pip install -r requirements.txt`.

For **AI mode**, you'll also need:
* A free API key from [Groq](https://console.groq.com/keys) (no credit card required)


## First-time setup

```bash
# 1. Clone the repository
git clone https://github.com/kvprash/Course-Recommendation-Agent.git
cd Course-Recommendation-Agent

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run in mock mode (no API key needed)
python course_agent.py --mock
```

If you see a learning path printed to the terminal, everything works. Now set up AI mode (see below).

---

## What the agent does

1. Takes a student's **name, background, goal, and known skills**.
2. Matches the student's goal with a target course from a built-in **course catalogue**.
3. Walks backwards through the **prerequisite chain** to find all required courses.
4. **Skips** a course when the student already has all the skills taught by that course.
5. Orders the remaining courses so that **prerequisites always come first**.
6. Uses an LLM to generate a **short personalized explanation** for every step.
7. Displays the complete learning path in the terminal.
8. Saves the complete recommendation as a **JSON file** inside the `outputs/` directory.

The recommendation logic is **deterministic**. The same student profile produces the same course path.

The LLM is used only for generating personalized explanations.

---

## Course Catalogue

The agent currently includes courses covering:

### Python / Programming

* **Python Basics**
* **Python for Data**
* **Object-Oriented Python**

### Data / Machine Learning

* **Statistics Fundamentals**
* **Intro to Machine Learning**
* **Deep Learning with PyTorch**

### Web Development

* **HTML & CSS Basics**
* **JavaScript Basics**
* **React Fundamentals**

### Backend

* **SQL & Databases**
* **Building APIs with Flask**

### DevOps / Cloud

* **Git & GitHub**
* **Docker Essentials**

Each course contains:

* Course ID
* Title
* Skills taught
* Difficulty level
* Estimated learning hours
* Prerequisites
* Course description

---

## Supported Goals

The agent can automatically map goals such as:

```text
data scientist
machine learning
ML engineer
deep learning
data analyst
frontend developer
frontend
web developer
full stack
backend developer
backend
devops
software developer
learn python
```

to the appropriate target course.

If no matching goal is found, the agent falls back to **Python Basics**.

---

## How the recommendation works

```text
Student Profile
      ↓
Background + Goal + Known Skills
      ↓
Goal Matching
      ↓
Target Course
      ↓
Prerequisite Chain
      ↓
Collect Required Courses
      ↓
Remove Courses Already Known
      ↓
Topological Ordering
      ↓
Personalized LLM Explanations
      ↓
Terminal Learning Path
      ↓
JSON Output
```

The prerequisite chain is collected first, then the courses are ordered so that every prerequisite appears before the course that depends on it.

---

## Personalized Explanations

For every recommended course, the LLM generates three pieces of information:

1. **Why it is the right next step for the student**
2. **What the student will be able to do after completing it**
3. **How the course connects to the student's goal**

The LLM is instructed to return the explanation as valid JSON.

---

## Mock Mode

The project works **without an API key**.

When no API key is available, the agent automatically switches to **MOCK mode** and generates built-in explanations.

This makes the project easy to demonstrate offline.

```bash
python course_agent.py --mock
```

You can also simply run the program without an API key and it will automatically use mock mode.

---

## AI Mode

Using Groq

Because the project uses the OpenAI-compatible client, you can configure an OpenAI-compatible endpoint such as Groq.

### Windows PowerShell

```powershell
$env:OPENAI_API_KEY="gsk_your_key_here"
$env:OPENAI_BASE_URL="https://api.groq.com/openai/v1"
$env:OPENAI_MODEL="groq/compound"
python course_agent.py
```

### Mac / Linux

```bash
export OPENAI_API_KEY="gsk_your_key_here"
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_MODEL="groq/compound"
python course_agent.py
```

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/course-recommendation-agent.git
cd course-recommendation-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run all sample profiles

```bash
python course_agent.py --all
```

### 4. Run in offline mock mode

```bash
python course_agent.py --mock
```

---

## Built-in Sample Profiles

The project includes four sample students:

### Maya

```text
Background:
Marketing coordinator, no coding background

Goal:
Become a data analyst

Known skills:
Excel, Reports
```

### Diego

```text
Background:
Self-taught JavaScript hobbyist, built small websites

Goal:
Become a frontend developer

Known skills:
HTML, CSS, JavaScript
```

### Priya

```text
Background:
Physics undergrad, has used Python for coursework

Goal:
Become a machine learning engineer

Known skills:
Python, Statistics, NumPy
```

### Sam

```text
Background:
Career-switcher from teaching, knows basic Git

Goal:
Become a backend developer

Known skills:
Git, HTML
```

---

## Run a Specific Profile

Run Maya:

```bash
python course_agent.py --profile maya
```

Run Diego:

```bash
python course_agent.py --profile diego
```

Run Priya:

```bash
python course_agent.py --profile priya
```

Run Sam:

```bash
python course_agent.py --profile sam
```

---

## Create a Custom Student Profile

You can also provide a student profile directly from the command line.

```bash
python course_agent.py \
  --name "John" \
  --background "Engineering student with basic programming knowledge" \
  --goal "Become a machine learning engineer" \
  --known python statistics numpy
```

The program also supports interactive input when no profile or custom arguments are supplied.

It asks for:

```text
Your name:
Your background:
Your goal:
Skills you already have:
```

---

## Example Learning Path

For a student whose goal is **Machine Learning**, the agent can build a prerequisite-aware path such as:

```text
Step 1: Python Basics
        ↓
Step 2: Statistics Fundamentals
        ↓
Step 3: Intro to Machine Learning
```

For a student whose goal is **Machine Learning Engineer**, the prerequisite chain can extend to:

```text
Step 1: Python Basics
        ↓
Step 2: Statistics Fundamentals
        ↓
Step 3: Intro to Machine Learning
        ↓
Step 4: Object-Oriented Python
        ↓
Step 5: Deep Learning with PyTorch
```

Courses that the student already fully knows are automatically removed from the final path.

---

## Terminal Output

The agent displays:

```text
======================================================================
 RECOMMENDED LEARNING PATH for Maya
======================================================================
 Goal: Become a data analyst
 Background: Marketing coordinator, no coding background
 Knows: excel, reports
----------------------------------------------------------------------

 Step 1: Python Basics (beginner, ~12h)
 Why: Variables, loops, functions, and your first Python programs.
 For you: ...
 Outcome: ...
 Goal: ...

 Step 2: Python for Data (beginner, ~10h)
 Why: Use pandas and numpy to load, clean, and explore data.
 For you: ...
 Outcome: ...
 Goal: ...

----------------------------------------------------------------------
 Total estimated time: ~22 hours
======================================================================
```

The program also calculates and displays the **total estimated learning time** for the recommended path.

---

## Output Files

Every generated recommendation is saved inside the:

```text
outputs/
```

directory.

The output filename contains the student's name and a timestamp:

```text
outputs/
└── maya_20260816_220000.json
```

The JSON file contains:

* Student profile
* Course order
* Course IDs
* Course titles
* Difficulty levels
* Estimated hours
* Skills
* Prerequisites
* Course descriptions
* Personalized explanations
* Saved timestamp
* Execution mode

---

## Project Structure

```
course-recommendation-agent/
│
├── course_agent.py
├── requirements.txt
├── README.md
└── outputs/
    ├── maya_*.json
    ├── diego_*.json
    ├── priya_*.json
```

---

## Key Features

* 🎯 Personalized learning recommendations
* 🧠 Deterministic recommendation engine
* 🔗 Prerequisite-aware course planning
* 🚫 Automatically skips already-known courses
* 📚 Built-in course catalogue
* 🤖 LLM-generated personalized explanations
* 📴 Offline mock mode
* 💻 Interactive command-line interface
* ⚙️ Custom command-line profiles
* 📊 Estimated total learning time
* 💾 Automatic JSON output
* 🔍 Easy-to-audit recommendation logic

---

## Technology Stack

* **Python**
* **OpenAI Python Client**
* **OpenAI-compatible LLM APIs**
* **Groq API support**
* **JSON**
* **Command-line interface**
* **Graph / prerequisite-based course planning**

---