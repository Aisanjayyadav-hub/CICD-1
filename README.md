# Complete CI/CD Project User Guide: Student Grade & Marks Calculator (VS Code + GitHub Actions)

A complete, beginner-friendly, end-to-end **Continuous Integration (CI)** and **Continuous Deployment (CD)** project guide built with **Python**, **Pytest**, **VS Code**, and **GitHub Actions**.

---

## 1. Project & GitHub Repository Details

* **Project Folder Name:** `student-grade-cicd`
* **Recommended GitHub Repository Name:** `student-grade-cicd-app`
* **GitHub Branch:** `main`
* **CI/CD Tool:** GitHub Actions (`.github/workflows/ci-cd.yml`)
* **Testing Framework:** `pytest`
* **Python Version:** `3.11`

---

## 2. How CI & CD Work in This Project (Simple Desi Analogy)

Think of CI/CD like a **school exam checking & report-card printing counter**:
1. **Continuous Integration (CI):** Every time you push new code to GitHub, an automated examiner (GitHub Actions) runs `pytest` on your code. If even one calculation is wrong, the examiner stops the process immediately.
2. **Continuous Deployment (CD):** Only after CI passes 100%, the CD job runs the main application, prints live student grade reports in the logs, packs the verified files into a release folder, and uploads a downloadable build artifact.

---

## 3. Complete Folder Structure & Exact Creation Commands

### Target Folder Structure
```text
student-grade-cicd/
├── .github/
│   └── workflows/
│       └── ci-cd.yml               # GitHub Actions CI & CD workflow file
├── src/
│   ├── __init__.py                 # Makes src a Python package
│   ├── grade_calculator.py         # Core logic (percentage & grade functions)
│   └── main.py                     # Main script to print live app output
├── tests/
│   ├── __init__.py                 # Makes tests a Python package
│   └── test_grade_calculator.py    # Automated unit tests (must start with test_)
├── .gitignore                      # Ignores venv/ and __pycache__/
├── requirements.txt                # Project dependencies (pytest)
└── README.md                       # This complete user guide
```

### Step-by-Step Terminal Commands to Create This Exact Structure (Git Bash)

Open **VS Code**, open the terminal (`Ctrl + \``) with **Git Bash**, and run these commands step by step:

#### Step A: Create the root project folder and move inside it
```bash
mkdir student-grade-cicd
cd student-grade-cicd
```

#### Step B: Create all subfolders at once
```bash
mkdir -p .github/workflows src tests
```

#### Step C: Create all empty files inside their exact folders
```bash
# 1. Create GitHub Actions workflow file
touch .github/workflows/ci-cd.yml

# 2. Create source code files inside src/
touch src/__init__.py src/grade_calculator.py src/main.py

# 3. Create unit test files inside tests/
touch tests/__init__.py tests/test_grade_calculator.py

# 4. Create root configuration and documentation files
touch .gitignore requirements.txt README.md
```

#### Step D: Verify your created structure & open in VS Code
```bash
# Verify every folder and file path
find . -maxdepth 3 -not -path '*/.*' -o -path './.github*' -o -path './.gitignore'

# Open this project folder directly in VS Code
code .
```

> **Windows PowerShell Alternative (if you use PowerShell instead of Git Bash):**
> ```powershell
> mkdir student-grade-cicd; cd student-grade-cicd
> mkdir .github\workflows, src, tests
> New-Item .github\workflows\ci-cd.yml, src\__init__.py, src\grade_calculator.py, src\main.py, tests\__init__.py, tests	est_grade_calculator.py, .gitignore, requirements.txt, README.md
> code .
> ```

---

## 4. Complete Source Code for Every File

Copy and paste the exact code below into each respective file in VS Code and save (`Ctrl + S`).

### File 1: `src/__init__.py`
```python
# Initializes the src package
```

### File 2: `src/grade_calculator.py`
```python
def calculate_percentage(marks_obtained: float, total_marks: float) -> float:
    """Calculate percentage from obtained and total marks."""
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")
    if marks_obtained < 0 or marks_obtained > total_marks:
        raise ValueError("Marks obtained must be between 0 and total marks")
    return round((marks_obtained / total_marks) * 100, 2)


def assign_grade(percentage: float) -> str:
    """Assign a letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"
```

### File 3: `src/main.py`
```python
from src.grade_calculator import calculate_percentage, assign_grade


def main():
    students = [
        {"name": "Aarav", "obtained": 465, "total": 500},
        {"name": "Priya", "obtained": 395, "total": 500},
        {"name": "Rohan", "obtained": 280, "total": 500},
        {"name": "Neha", "obtained": 175, "total": 500},
    ]

    print("================================================")
    print("     STUDENT GRADE REPORT - LIVE CD OUTPUT      ")
    print("================================================")
    for student in students:
        pct = calculate_percentage(student["obtained"], student["total"])
        grade = assign_grade(pct)
        print(f"Student: {student['name']:<8} | Percentage: {pct:>6}% | Grade: {grade}")
    print("================================================")


if __name__ == "__main__":
    main()
```

### File 4: `tests/__init__.py`
```python
# Initializes the tests package
```

### File 5: `tests/test_grade_calculator.py`
```python
import pytest
from src.grade_calculator import calculate_percentage, assign_grade


def test_calculate_percentage():
    assert calculate_percentage(450, 500) == 90.0
    assert calculate_percentage(375, 500) == 75.0


def test_calculate_percentage_invalid():
    with pytest.raises(ValueError):
        calculate_percentage(100, 0)
    with pytest.raises(ValueError):
        calculate_percentage(550, 500)


def test_assign_grade():
    assert assign_grade(92.0) == "A+"
    assert assign_grade(80.0) == "A"
    assert assign_grade(65.0) == "B"
    assert assign_grade(45.0) == "C"
    assert assign_grade(30.0) == "F"
```

### File 6: `requirements.txt`
```text
pytest==8.3.4
```

### File 7: `.gitignore`
```text
__pycache__/
*.py[cod]
.pytest_cache/
venv/
.venv/
release_build/
.DS_Store
```

### File 8: `.github/workflows/ci-cd.yml`
```yaml
name: Student Grade CI/CD Pipeline

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  # ====================================================
  # JOB 1: Continuous Integration (CI) - Automated Tests
  # ====================================================
  continuous-integration:
    name: CI - Install & Run Pytest
    runs-on: ubuntu-latest

    steps:
      - name: 1. Checkout Repository Code
        uses: actions/checkout@v4

      - name: 2. Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: 3. Install Dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: 4. Run Automated Unit Tests
        env:
          PYTHONPATH: .
        run: pytest -v

  # ====================================================
  # JOB 2: Continuous Deployment (CD) - Run & Package
  # ====================================================
  continuous-deployment:
    name: CD - Run App & Upload Release Artifact
    runs-on: ubuntu-latest
    needs: continuous-integration
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'

    steps:
      - name: 1. Checkout Repository Code
        uses: actions/checkout@v4

      - name: 2. Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: 3. Run Application & Print Live Output
        env:
          PYTHONPATH: .
        run: python src/main.py

      - name: 4. Package Production Release Build
        run: |
          mkdir -p release_build
          cp -r src requirements.txt README.md release_build/
          echo "Project: Student Grade Calculator" > release_build/BUILD_INFO.txt
          echo "Build Number: ${{ github.run_number }}" >> release_build/BUILD_INFO.txt
          echo "Commit ID: ${{ github.sha }}" >> release_build/BUILD_INFO.txt

      - name: 5. Upload Release Artifact to GitHub
        uses: actions/upload-artifact@v4
        with:
          name: student-grade-release-v${{ github.run_number }}
          path: release_build/
```

---

## 5. Step-by-Step: Test Locally in VS Code

Before pushing to GitHub, verify everything works on your computer using these commands in Git Bash:

```bash
# 1. Create a virtual environment
python -m venv venv

# 2. Activate virtual environment (Windows Git Bash)
source venv/Scripts/activate

# 3. Install pytest
pip install -r requirements.txt

# 4. Run automated tests locally (Should show 3 passed)
PYTHONPATH=. pytest -v

# 5. Run main application locally (Should print student grade table)
PYTHONPATH=. python src/main.py
```

---

## 6. Step-by-Step: Create GitHub Repository & Push Code

### Part A: Create the Repository on GitHub
1. Open [GitHub](https://github.com) and sign in to your account.
2. Click the **`+`** icon in the top-right corner and select **New repository**.
3. Set **Repository name** to: `student-grade-cicd-app`
4. Keep the repository **Public**.
5. **Important:** Leave **Add a README file**, **.gitignore**, and **license** completely unchecked (we already created them locally).
6. Click **Create repository** and copy the HTTPS repository URL (e.g., `https://github.com/<YOUR-USERNAME>/student-grade-cicd-app.git`).

### Part B: Push Code from VS Code Terminal
Run these commands one by one in your VS Code Git Bash terminal:

```bash
git init
git add .
git commit -m "Initial commit: Student Grade Calculator with CI/CD"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/student-grade-cicd-app.git
git push -u origin main
```

---

## 7. How to View GitHub Actions & Check Your Output

1. Go to your `student-grade-cicd-app` repository on GitHub.
2. Click the **Actions** tab in the top navigation bar.
3. Click on the workflow run titled **Initial commit: Student Grade Calculator with CI/CD**.
4. Inspect both jobs:
   * **View Test Report:** Click **CI - Install & Run Pytest** on the left -> expand **4. Run Automated Unit Tests** to see `3 passed`.
   * **View Live Program Output:** Click **CD - Run App & Upload Release Artifact** on the left -> expand **3. Run Application & Print Live Output** to see the formatted student grade report table.
   * **Download Release Package:** Click **Summary** at the top-left -> scroll down to **Artifacts** -> download `student-grade-release-v1`.

---

## 8. Quick Troubleshooting Rules

* **Test files must start with `test_`:** Name test files `test_<name>.py`. Otherwise `pytest` will not detect them.
* **Always pass `PYTHONPATH=.`:** Ensures Python locates the `src` folder without `ModuleNotFoundError`.
* **If `git push` says `fetch first`:** Run `git pull origin main --rebase` first, then run `git push origin main`.
