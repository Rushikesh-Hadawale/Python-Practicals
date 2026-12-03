# Import the csv module to read CSV files
import csv

# Import Path to locate files inside our project
from pathlib import Path

# Get the location of this Python file
BASE_DIR = Path(__file__).parent

# Define the locations of our CSV files
STUDENT_FILE = BASE_DIR / "data" / "students.csv"
JOB_FILE = BASE_DIR / "data" / "jobs.csv"


# Function to read student records from CSV

# Function to read student records from CSV
def read_students():
    students = []
    student_ids = []  # Store IDs to check for duplicates

    try:
        with open(STUDENT_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Check whether required columns are present
            required_columns = [
                "student_id", "name", "programme", "percentage", "skills"
            ]

            if not reader.fieldnames:
                print("Error: students.csv is empty or has no headings.")
                return students

            missing_columns = []

            for column in required_columns:
                if column not in reader.fieldnames:
                    missing_columns.append(column)

            if missing_columns:
                print("Missing columns in students.csv:", missing_columns)
                return students

            # Read and check each student record
            for row in reader:

                student_id = (row.get("student_id") or "").strip()

                # Skip duplicate student IDs
                if student_id and student_id in student_ids:
                    print("Skipping student:", student_id, "- Duplicate student ID.")
                    continue

                # Store ID if it is not blank
                if student_id:
                    student_ids.append(student_id)

                students.append(row)

    except FileNotFoundError:
        print("Error: students.csv file was not found.")

    except Exception as e:
        print("Error reading students file:", e)

    return students



# Function to read and validate job records from CSV
def read_jobs():
    jobs = []

    try:
        with open(JOB_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Check whether required columns are present
            required_columns = [
                "job_id", "job_role", "min_percentage", "required_skills"
            ]

            if not reader.fieldnames:
                print("Error: jobs.csv is empty or has no headings.")
                return jobs

            missing_columns = []

            for column in required_columns:
                if column not in reader.fieldnames:
                    missing_columns.append(column)

            if missing_columns:
                print("Missing columns in jobs.csv:", missing_columns)
                return jobs

            # Validate each job record
            for row in reader:

                # Check for missing Job ID
                if not (row.get("job_id") or "").strip():
                    print("Skipping job: Job ID is missing.")
                    continue

                # Check for missing job role
                if not (row.get("job_role") or "").strip():
                    print("Skipping job: Job role is missing.")
                    continue

                # Check for missing required skills
                if not (row.get("required_skills") or "").strip():
                    print("Skipping job: Required skills are missing.")
                    continue

                # Check minimum percentage
                try:
                    minimum_percentage = float(
                        row.get("min_percentage") or ""
                    )

                    if minimum_percentage < 0 or minimum_percentage > 100:
                        print(
                            "Skipping job:", row["job_role"],
                            "- Minimum percentage must be between 0 and 100."
                        )
                        continue

                except ValueError:
                    print(
                        "Skipping job:", row["job_role"],
                        "- Minimum percentage must be a valid number."
                    )
                    continue

                # Add valid job records to the list
                jobs.append(row)

    except FileNotFoundError:
        print("Error: jobs.csv file was not found.")

    except Exception as e:
        print("Error reading jobs file:", e)

    return jobs

def normalize_skills(skill_text):
    # Handle missing skills
    if not skill_text:
        return []

    # Split skills using semicolon
    skills = skill_text.split(";")

    # Remove spaces and convert to lowercase
    normalized = [skill.strip().lower() for skill in skills if skill.strip()]

    return normalized

def validate_student(student):
    errors = []

    # Check if student ID is missing
    if not (student.get("student_id") or "").strip():
        errors.append("Student ID is missing")

    # Check if student name is missing
    if not (student.get("name") or "").strip():
        errors.append("Student name is missing")

    # Check if programme is missing
    if not (student.get("programme") or "").strip():
        errors.append("Programme is missing")

    # Check if skills are missing
    if not (student.get("skills") or "").strip():
        errors.append("Skills are missing")

    # Check percentage safely
    try:
        percentage = float(student.get("percentage") or "")

        if percentage < 0 or percentage > 100:
            errors.append("Percentage must be between 0 and 100")

    except ValueError:
        errors.append("Percentage must be a valid number")

    return errors

# Function to check academic eligibility
def check_academic_eligibility(student, job):
    try:
        student_percentage = float(student["percentage"])
        minimum_percentage = float(job["min_percentage"])

        if student_percentage >= minimum_percentage:
            return True, "Academic criteria met"
        else:
            return False, "Minimum percentage not met"

    except ValueError:
        return False, "Invalid job minimum percentage"
    
# Function to compare student skills with job requirements
def match_skills(student, job):
    student_skills = normalize_skills(student["skills"])
    required_skills = normalize_skills(job["required_skills"])

    matched_skills = []
    missing_skills = []

    # Check every required skill
    for skill in required_skills:

        if skill in student_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    # Calculate the skill match score
    if len(required_skills) > 0:
        score = (len(matched_skills) / len(required_skills)) * 100

    else:
        score = 0

    return matched_skills, missing_skills, score  

# Function to save the placement analysis into a CSV file
def generate_report(students, jobs):

    # Create the reports folder if it does not exist
    report_folder = BASE_DIR / "reports"
    report_folder.mkdir(exist_ok=True)

    # Create the report file
    report_file = report_folder / "placement_report.csv"

    # Define the columns for our report
    fieldnames = [
        "student_id",
        "name",
        "programme",
        "percentage",
        "job_role",
        "minimum_percentage",
        "academic_status",
        "matched_skills",
        "missing_skills",
        "skill_match_score"
    ]

    # Open the file in write mode
    with open(report_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Write the column headings
        writer.writeheader()

        # Analyse every student against every job
        for student in students:

            errors = validate_student(student)

            if not errors:

                for job in jobs:

                    matched, missing, score = match_skills(student, job)

                    eligible, reason = check_academic_eligibility(student, job)

                    # Write one row for each student-job comparison
                    writer.writerow({
                        "student_id": student["student_id"],
                        "name": student["name"],
                        "programme": student["programme"],
                        "percentage": student["percentage"],
                        "job_role": job["job_role"],
                        "minimum_percentage": job["min_percentage"],
                        "academic_status": reason,
                        "matched_skills": ", ".join(matched),
                        "missing_skills": ", ".join(missing),
                        "skill_match_score": round(score, 2)
                    })

    print("\nReport generated successfully!")
    print("Report location:", report_file)  

# Nested structure of skill categories
skill_categories = {
    "Programming": {
        "Python": {
            "Flask": {},
            "FastAPI": {}
        },
        "Java": {}
    },
    "Database": {
        "SQL": {}
    }
}


# Recursive function to display and count skill categories
def display_skill_categories(categories, level=0):

    count = 0

    # Base case: stop when there are no more categories
    if not categories:
        return 0

    # Loop through each category
    for category, subcategories in categories.items():

        # Display category with indentation
        print("  " * level + "- " + category)

        count += 1

        # Recursive call to explore child categories
        count += display_skill_categories(subcategories, level + 1)

    return count

# Main function
def main():
    students = read_students()
    jobs = read_jobs()

    print("\n===== STUDENT VALIDATION =====")

    for student in students:
        errors = validate_student(student)

        if errors:
            print(student["student_id"], ":", errors)
        else:
            print(student["student_id"], ": Valid record")

    print("\n===== NORMALIZED STUDENT SKILLS =====")

    for student in students:
        errors = validate_student(student)

    # Skip students with invalid records
        if errors:
            continue

        skills = normalize_skills(student["skills"])
        print(student["name"], ":", skills)

    print("\n===== ACADEMIC ELIGIBILITY =====")

    for student in students:
        errors = validate_student(student)

        if not errors:
            for job in jobs:
                eligible, reason = check_academic_eligibility(student, job)

                print(
                    student["name"],
                    "->",
                    job["job_role"],
                    ":",
                    reason
                )

    print("\n===== SKILL GAP ANALYSIS =====")

    for student in students:
        errors = validate_student(student)

        if not errors:

            for job in jobs:
                matched, missing, score = match_skills(student, job)

                eligible, reason = check_academic_eligibility(student, job)

                print("\nStudent:", student["name"])
                print("Job Role:", job["job_role"])
                print("Academic Status:", reason)
                print("Matched Skills:", matched)
                print("Missing Skills:", missing)
                print("Skill Match Score:", round(score, 2), "%")

    # Generate report only when both input files contain data
    if students and jobs:
        generate_report(students, jobs)
    else:
        print("\nReport not generated because student or job data is missing.")

    # Display the nested skill categories
    print("\n===== RECURSIVE SKILL CATEGORIES =====")

    total_categories = display_skill_categories(skill_categories)

    print("Total categories:", total_categories)

# Run the main function
if __name__ == "__main__":
    main()
    
print("\nTest 1 - Empty category:")
print("Count:", display_skill_categories({}))

print("\nTest 2 - One child:")
print("Count:", display_skill_categories({"Python": {}}))

print("\nTest 3 - Multiple nested levels:")

test_categories = {
    "Programming": {
        "Python": {
            "Flask": {
                "REST API": {}
            }
        }
    }
}

print("Count:", display_skill_categories(test_categories))