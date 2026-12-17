---
name: ai-resume-analyzer
description: Work on the AI Resume Analyzer repository, a small Python command-line project that reads a plain-text resume, detects listed technical skills, calculates a simple score, and reports skills not found. Use this skill when explaining, running, debugging, testing, or extending this project.
---

# AI Resume Analyzer — Project Skill

## Project overview

This repository contains a beginner-friendly Python resume analyzer. Its current implementation is a deterministic keyword matcher, not a machine-learning model or an LLM-powered system.

Current repository files:

- `resume_analyzer.py` — application logic and command-line output.
- `sample_resume.txt` — example resume text read by the program.
- `requirements.txt` — states that no external libraries are required.
- `README.md` — brief project description and run command.

## Current behavior

The program currently:

1. Defines a fixed list of ten skills: `python`, `machine learning`, `deep learning`, `sql`, `pandas`, `numpy`, `tensorflow`, `pytorch`, `git`, and `data analysis`.
2. Opens `sample_resume.txt` from the current working directory using UTF-8 text encoding.
3. Converts the resume text to lowercase.
4. Checks whether each skill phrase occurs in the resume using substring matching.
5. Adds 10 points for every detected skill and prints the result out of 100.
6. Prints the detected skills and the skills from the database that were not found.

The current program uses a sample file path directly in the source code. It does not yet accept a resume path as a command-line argument, parse PDF or DOCX files, use a web interface, call an AI API, or understand skills semantically.

## How to run

Run commands from the repository root:

```bash
python resume_analyzer.py
```

No third-party packages are currently needed. A virtual environment is optional for this version. The file `sample_resume.txt` must be present in the working directory when the script runs.

## Development instructions

When changing this project:

- First inspect `resume_analyzer.py`, `README.md`, `requirements.txt`, and any relevant sample data. Treat the checked-in source code as the authority for current behavior.
- Keep the implementation beginner-friendly and use clear Python names, small functions, and helpful comments where they improve understanding.
- Preserve the lightweight, standard-library-only design unless the requested feature genuinely requires an external dependency.
- Do not describe keyword matching as AI, machine learning, NLP, or semantic understanding. Clearly distinguish existing functionality from proposed enhancements.
- Keep the skill list in one maintainable location. When adding or removing skills, ensure the scoring denominator and recommendations remain consistent with the skill database.
- Avoid changing the user's sample resume or exposing personal resume data unless the task explicitly requires it.
- Handle missing or unreadable input files with a clear, actionable error message if input handling is being improved.
- Prefer deterministic output. For example, sort missing-skill recommendations rather than relying on set iteration order.
- Avoid substring false positives when improving matching. Consider word-boundary or normalized phrase matching, and add tests for punctuation, capitalization, and similar words.
- Do not add credentials, API keys, personal resume contents, or other secrets to source control.
- Update `README.md` and `requirements.txt` whenever usage instructions or dependencies change.

## Expected output

The existing script prints a heading followed by:

- `Resume Score: <score>/100`
- `Detected Skills:` with each detected skill
- `Recommended Skills:` with each skill not detected

Keep these labels recognizable unless the requested change calls for a different output format.

## Testing and verification

There is currently no test suite in the repository. After making a change:

1. Run `python resume_analyzer.py` from the repository root.
2. Check that the score is between 0 and 100 and is consistent with the number of detected skills.
3. Check that detected and missing skills do not overlap and together account for the complete skill database.
4. Test edge cases relevant to the change, such as an empty resume, a missing file, mixed capitalization, punctuation, or a resume containing none or all of the listed skills.
5. If tests are added, use Python's built-in `unittest` unless another test framework is explicitly requested.

## Safe extension ideas

Possible future features include accepting a resume file path as an argument, supporting PDF/DOCX extraction, configurable skill databases, category-based scoring, a clear report format, and optional AI-assisted feedback. These are future enhancements only; do not imply they already exist. For any AI/API integration, make the provider optional where practical, keep secrets in environment variables, and explain privacy implications before sending resume content to an external service.

## Response guidance for coding agents

When helping with this repository:

- Explain the existing implementation before proposing a large redesign.
- Make the smallest change that satisfies the request.
- State which files were changed and how to run or verify the result.
- Be explicit about limitations and distinguish implemented features from recommendations.
