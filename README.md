# Revenue Forecasting — Learning Starter

This is an AI-assisted study scaffold, not a completed assignment or a ready-to-submit solution. All model logic, analysis, results, tests and interpretation remain learner tasks. Use it only in accordance with the course's permitted assistance rules.

## Problem
Estimate total revenue in the next 30 days from historical transactions, for a selected country and for all countries. The case study uses JSON transaction files derived from the Online Retail dataset. The course distributes adapted data; use that data rather than substituting the original UCI spreadsheet.

Course resource: https://github.com/aavail/ai-workflow-capstone

## Windows / VS Code setup
1. Extract this ZIP and open its inner folder in VS Code.
2. Open the course resource. Choose Code > Download ZIP and extract the official course files separately.
3. Consult the course README and place only the permitted training JSON files in data/. Keep production evaluation data in a separate folder.
4. In the VS Code PowerShell terminal, run:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe inspect_data.py data
   ```
5. Read STUDY_PLAN.md, implement one task at a time, record your decisions and results, and write your own report.

The included inspection utility prints JSON file shapes/field names; it does not perform ingestion, modeling or the scored analysis.

## Folder map
- data/: learner's permitted source data
- ingestion.py: normalize and validate inputs
- eda.py: investigate revenue patterns
- features.py: construct chronological training examples
- train.py: compare and select models
- predict.py: load model and forecast
- app.py: design API routes
- logger.py: record requests and results
- monitoring.py: compare forecasts with observed revenue
- tests/: implement tests with temporary files
- reports/: organize evidence and write findings
- visualizations/: save generated charts
- models/: store trained model artifacts
- logs/: store runtime logs
- Dockerfile.example: incomplete container exercise

## Before publishing
Only upload work that you are permitted to share. Do not upload credentials, personal transaction identifiers, virtual environments or files you do not have permission to redistribute. Check the course Honor Code. Do not submit this study scaffold as your finished work.

## GitHub and submission (once your own implementation is complete)
1. Create a new public repository on GitHub named ai-revenue-forecasting-system. Leave it empty (do not initialize with README).
2. Open the completed project folder in VS Code. Run:
   ```
   git init
   git add .
   git status
   git commit -m "Initial revenue forecasting implementation"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/ai-revenue-forecasting-system.git
   git push -u origin main
   ```
3. Verify the source, report, plots, reproducible setup instructions and actual test output are accessible to peers.
4. Open Coursera's Capstone Project Peer Review > My submission.
5. Choose your descriptive project title and paste the public URL of your own completed repository.
6. Confirm the Honor Code only if you can truthfully agree, submit, and complete any required peer reviews.
