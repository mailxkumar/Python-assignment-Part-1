# Assignment Part 1 - Student grade tracker

# Task 1- Data parsing and profile cleaning

raw_students = [
    {"name": " ayesha SHARMA ",  "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": " Priya Nair ",      "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []  # will hold the cleaned versions

for student in raw_students:
    # Step 1: clean the name — strip whitespace, then title-case it
    clean_name = student["name"].strip().title()

    # Step 2: roll number should be an integer, not a string
    clean_roll = int(student["roll"])

    # Step 3: split the marks string on ", " and convert each piece to int
    clean_marks = [int(m) for m in student["marks_str"].split(", ")]

    # Step 4: validate that every word in the name is purely alphabetic
    words = clean_name.split()
    is_valid = all(word.isalpha() for word in words)
    validity_label = " Valid name" if is_valid else " Invalid name"

    # Build the cleaned student dict
    cleaned = {
        "name":  clean_name,
        "roll":  clean_roll,
        "marks": clean_marks,
    }
    cleaned_students.append(cleaned)

    # Print the profile card
    print("================================")
    print(f"Student : {clean_name}   {validity_label}")
    print(f"Roll No : {clean_roll}")
    print(f"Marks   : {clean_marks}")
    print("================================")

# After all students, find roll 103 and print name in both cases
for s in cleaned_students:
    if s["roll"] == 103:
        print(f"\nRoll 103 name in ALL CAPS  : {s['name'].upper()}")
        print(f"Roll 103 name in lowercase : {s['name'].lower()}")
        break



# TASK 2 — Marks Analysis Using Loops & Conditionals


print("\n" + "=" * 50)
print("TASK 2 — Marks Analysis")
print("=" * 50)

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# Grade helper — takes a single mark and returns the letter grade
def get_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    else:
        return "F"

# Print each subject with its grade
print(f"\nSubject-wise report for {student_name}:")
for subject, mark in zip(subjects, marks):
    grade = get_grade(mark)
    print(f"  {subject:<12} : {mark}  [{grade}]")

# Calculate summary stats
total   = sum(marks)
average = round(total / len(marks), 2)

# Find highest and lowest scoring subjects
highest_idx = marks.index(max(marks))
lowest_idx  = marks.index(min(marks))

print(f"\nTotal marks  : {total}")
print(f"Average marks: {average}")
print(f"Highest      : {subjects[highest_idx]} ({marks[highest_idx]})")
print(f"Lowest       : {subjects[lowest_idx]} ({marks[lowest_idx]})")

# --- While loop: interactive marks-entry system ---
print("\n--- New Subject Entry (type 'done' to stop) ---")
new_subjects = []
new_marks    = []

while True:
    subject_input = input("Enter subject name (or 'done' to stop): ").strip()
    if subject_input.lower() == "done":
        break

    # Ask for marks and validate
    marks_input = input(f"Enter marks for {subject_input} (0–100): ").strip()

    # Check if it's a number
    if not marks_input.replace(".", "").isdigit():
        print(" Warning: that is not a valid number. Entry skipped.")
        continue

    mark_value = float(marks_input)
    if not (0 <= mark_value <= 100):
        print(" Warning: marks must be between 0 and 100. Entry skipped.")
        continue

    new_subjects.append(subject_input)
    new_marks.append(int(mark_value))
    print(f"  Added: {subject_input} — {int(mark_value)}")

print(f"\nNew subjects added: {len(new_subjects)}")

# Updated average across all subjects (original + new)
all_marks  = marks + new_marks
new_average = round(sum(all_marks) / len(all_marks), 2)
print(f"Updated average (all subjects): {new_average}")



# TASK 3 — Class Performance Summary


print("\n" + "=" * 50)
print("TASK 3 — Class Performance Summary")
print("=" * 50)

class_data = [
    ("Ayesha Sharma", [88, 72, 95, 60, 78]),
    ("Rohit Verma",   [55, 68, 49, 72, 61]),
    ("Priya Nair",    [91, 85, 88, 94, 79]),
    ("Karan Mehta",   [40, 55, 38, 62, 50]),
    ("Sneha Pillai",  [75, 80, 70, 68, 85]),
]

# Print table header
print(f"\n{'Name':<20} | {'Average':>7} | {'Status'}")
print("-" * 42)

passed_count = 0
failed_count = 0
averages     = []   # store all averages to compute class average later
topper_name  = ""
topper_avg   = 0

for name, student_marks in class_data:
    avg    = round(sum(student_marks) / len(student_marks), 2)
    status = "Pass" if avg >= 60 else "Fail"

    averages.append(avg)
    print(f"{name:<20} | {avg:>7.2f} | {status}")

    if status == "Pass":
        passed_count += 1
    else:
        failed_count += 1

    # Track the topper
    if avg > topper_avg:
        topper_avg  = avg
        topper_name = name

# Summary after the table
print(f"\nStudents passed : {passed_count}")
print(f"Students failed : {failed_count}")
print(f"Class topper    : {topper_name} ({topper_avg})")
print(f"Class average   : {round(sum(averages) / len(averages), 2)}")



# TASK 4 — String Manipulation Utility


print("\n" + "=" * 50)
print("TASK 4 — String Manipulation")
print("=" * 50)

essay = ("  python is a versatile language. "
         "it supports object oriented, functional, and procedural programming. "
         "python is widely used in data science and machine learning.  ")

# Step 1: strip leading/trailing whitespace — all subsequent steps use clean_essay
clean_essay = essay.strip()
print(f"\nStep 1 - Stripped essay:\n{clean_essay}")

# Step 2: Title Case
print(f"\nStep 2 - Title Case:\n{clean_essay.title()}")

# Step 3: count occurrences of "python" (clean_essay is already lowercase)
python_count = clean_essay.count("python")
print(f"\nStep 3 - 'python' appears {python_count} time(s)")

# Step 4: replace "python" with "Python 🐍"
replaced = clean_essay.replace("python", "Python 🐍")
print(f"\nStep 4 - After replacement:\n{replaced}")

# Step 5: split into sentences on ". " then print numbered
sentences = clean_essay.split(". ")
print("\nStep 5 - Sentences list:")
print(sentences)

print("\nNumbered sentences:")
for i, sentence in enumerate(sentences, start=1):
    # Add a period at the end if the sentence doesn't already end with one
    if not sentence.endswith("."):
        sentence = sentence + "."
    print(f"{i}. {sentence}")
