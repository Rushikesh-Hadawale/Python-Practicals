cat > tests/TESTING.md <<'EOF'
# Testing Documentation

The Placement Eligibility and Skill-Gap Analyzer was tested using different input conditions to check whether it works correctly and handles errors safely.

## 1. Normal Execution
- Tested the program with the original student and job datasets.
- Verified that student records were processed.
- Verified academic eligibility and skill-gap analysis.
- Verified that the placement report was generated.

## 2. Missing File Tests
- Temporarily removed students.csv and checked program handling.
- Temporarily removed jobs.csv and checked program handling.
- Verified that missing files were reported safely.

## 3. Student Validation Tests
- Tested missing student name.
- Tested missing student ID.
- Tested missing programme.
- Tested missing skills.
- Tested blank percentage.
- Tested non-numeric percentage.
- Tested percentage above 100.
- Tested duplicate student ID.

## 4. Job Validation Tests
- Tested missing job ID.
- Tested missing job role.
- Tested missing required skills.
- Tested blank minimum percentage.
- Tested non-numeric minimum percentage.
- Tested minimum percentage above 100.

## 5. Malformed CSV Tests
- Tested student rows with missing fields.
- Tested job rows with missing required skill values.
- Verified that malformed values were handled without unexpected crashes.

## 6. Skill Matching Tests
- Verified matching skills.
- Verified missing skills.
- Verified skill match percentage.
- Verified academic eligibility separately from skill matching.

## 7. Recursion Tests
- Tested an empty category.
- Tested a category with one child.
- Tested a nested skill category.
- Verified the recursive category count.

## Conclusion
The program was tested with normal, invalid, missing and duplicate data. The tests helped verify data validation, academic eligibility, skill matching, recursive processing and report generation.
EOF