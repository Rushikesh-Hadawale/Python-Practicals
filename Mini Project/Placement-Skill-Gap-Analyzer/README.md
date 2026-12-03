# Placement Eligibility and Skill-Gap Analyzer

## About the Project
The Placement Eligibility and Skill-Gap Analyzer is a Python-based project that checks students' academic eligibility for different job roles and compares their skills with the skills required by companies.

The program reads student and job information from CSV files, validates the data, calculates skill-match scores, identifies missing skills and generates a placement analysis report.

## Features
- Reads student and job data from CSV files.
- Validates student records and job requirements.
- Detects duplicate student IDs.
- Normalizes skills by converting them to lowercase.
- Checks academic eligibility based on minimum percentage.
- Identifies matched and missing skills.
- Calculates skill-match percentage.
- Generates a CSV placement report.
- Uses recursion to display nested skill categories.
- Handles errors such as missing files, invalid values and missing columns.

## Technologies Used
- Python 3
- CSV module
- pathlib module
- File handling
- Functions
- Loops and conditional statements
- Exception handling
- Recursion

## Project Structure
```text
Placement-Skill-Gap-Analyzer/
├── main.py
├── README.md
├── AI_Verification_Log.md
├── data/
│   ├── students.csv
│   └── jobs.csv
├── reports/
│   └── placement_report.csv
├── tests/
└── screenshots/
```

## How to Run the Project

1. Download or clone the project.
2. Open the project folder in VS Code.
3. Open the terminal inside VS Code.
4. Run the following command:

```bash
python3 main.py
```

The program will display student validation, normalized skills, academic eligibility, skill-gap analysis and recursive skill categories.

The generated report will be saved inside the `reports` folder as `placement_report.csv`.

## Skill-Match Formula

Skill Match Score is calculated using the following formula:

Skill Match Score = (Number of Matched Skills / Total Required Skills) × 100

The result is rounded to two decimal places where necessary.

## Academic Eligibility

A student is academically eligible for a job role if their percentage is equal to or greater than the minimum percentage required for that role.

Academic eligibility and skill-match score are calculated separately.

## Output
The generated CSV report contains:

- Student ID
- Student Name
- Programme
- Percentage
- Job Role
- Minimum Percentage
- Academic Status
- Matched Skills
- Missing Skills
- Skill Match Score

## Recursion
The project uses a recursive function to display and count nested skill categories. It also tests recursion with an empty category, a category with one child and multiple nested levels.

## Limitations
- The project uses sample CSV data rather than a live database.
- Skill matching is based on exact skill names after normalization.
- The project does not use machine learning to rank candidates.

## Conclusion
This project helps analyze student placement eligibility and skill gaps by comparing academic performance and existing skills with job requirements. It also demonstrates Python concepts such as file handling, CSV processing, functions, loops, validation, exception handling and recursion.


---

## Screenshots and Execution Evidence

### 1. Baseline Program Execution

The following screenshots show the normal execution of the project.

![Baseline Execution A](screenshots/01_baseline_execution_a.png)

![Baseline Execution B](screenshots/01_baseline_execution_b.png)

![Baseline Execution C](screenshots/01_baseline_execution_c.png)

### 2. Recursive Skill Categories and Tests

This screenshot shows the recursive skill category structure and test cases.

![Recursion Tests](screenshots/02_recursion_tests.png)

### 3. Duplicate Student ID Validation

This screenshot demonstrates how the program detects and skips duplicate student IDs.

![Duplicate ID Validation](screenshots/03_duplicate_id_validation.png)

### 4. Generated Placement Report

This screenshot shows the generated placement report containing student details, academic eligibility, matched skills, missing skills and skill match scores.

![Placement Report](screenshots/04_placement_report.png)

### 5. Invalid Percentage Validation

This screenshot demonstrates how the program handles invalid percentage values.

![Invalid Percentage](screenshots/05_invalid_percentage.png)
