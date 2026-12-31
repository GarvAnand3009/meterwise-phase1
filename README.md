**MeterWise Phase 1**

**Project Overview**

MeterWise Phase 1 focuses on analysing one year of grid and generator electricity meter readings for Palm Grove Residents Welfare Association.

**Week 1 — Repository and Environment Setup**

Created the Git repository and development branch.

Stored all twelve monthly CSV files in the local data/raw/ directory without modification.

Configured a Python 3.12.4 virtual environment.

Generated requirements.txt for reproducible dependency installation.

Successfully tested dependency installation in a fresh virtual environment.

Implemented and successfully executed the Python environment check.

Environment Setup

**Create a virtual environment:**

python -m venv .venv

Activate the virtual environment:

.\.venv\Scripts\Activate.ps1

Install the required dependencies:

python -m pip install -r requirements.txt

Environment Verification

python check_env.py
python -m pip check

**Verified output:**

Python version: 3.12.4
Environment check: PASSED
No broken requirements found.

**Data Confidentiality**

The twelve original monthly CSV files are stored locally in data/raw/. Client datasets are excluded from version control to maintain data confidentiality.
