



raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

var_CleanedStudents = []
for var_RawEntry in raw_students:
    var_CleanName = var_RawEntry["name"].strip().title()  # strip spaces, fix casing
    var_CleanRoll = int(var_RawEntry["roll"])              # roll stored as string, convert
    var_MarksList = [int(m) for m in var_RawEntry["marks_str"].split(", ")]  # "88, 72" → [88, 72]
    var_CleanStudent = {
        "name":  var_CleanName,
        "roll":  var_CleanRoll,
        "marks": var_MarksList
    }
    var_CleanedStudents.append(var_CleanStudent)
    var_IsValidName = all(word.isalpha() for word in var_CleanName.split())

    if var_IsValidName:
        var_ValidationMsg = "✓ Valid name"
    else:
        var_ValidationMsg = "✗ Invalid name"


    print(f"\n{var_ValidationMsg}")
    print("================================")
    print(f"Student : {var_CleanName}")
    print(f"Roll No : {var_CleanRoll}")
    print(f"Marks   : {var_MarksList}")
    print("================================")


for var_Student in var_CleanedStudents:
    if var_Student["roll"] == 103:
        var_FoundName = var_Student["name"]
        print(f"\nStudent with Roll 103:")
        print(f"  ALL CAPS  : {var_FoundName.upper()}")
        print(f"  lowercase : {var_FoundName.lower()}")







var_StudentName = "Ayesha Sharma"
var_Subjects    = ["Math", "Physics", "CS", "English", "Chemistry"]
var_Marks       = [88, 72, 95, 60, 78]
print(f"\nSubject-wise report for {var_StudentName}:\n")


for var_Idx in range(len(var_Subjects)):
    var_SubjectName = var_Subjects[var_Idx]
    var_SubjectMark = var_Marks[var_Idx]
    if var_SubjectMark >= 90:
        var_Grade = "A+"
    elif var_SubjectMark >= 80:
        var_Grade = "A"
    elif var_SubjectMark >= 70:
        var_Grade = "B"
    elif var_SubjectMark >= 60:
        var_Grade = "C"
    else:
        var_Grade = "F"
    print(f"  {var_SubjectName:<12} : {var_SubjectMark}   [{var_Grade}]")


var_TotalMarks   = sum(var_Marks)
var_AvgMarks     = round(var_TotalMarks / len(var_Marks), 2)
var_HighestMark  = max(var_Marks)
var_LowestMark   = min(var_Marks)
var_HighestSubj  = var_Subjects[var_Marks.index(var_HighestMark)]
var_LowestSubj   = var_Subjects[var_Marks.index(var_LowestMark)]
print(f"\n  Total Marks   : {var_TotalMarks}")
print(f"  Average Marks : {var_AvgMarks}")
print(f"  Highest Score : {var_HighestSubj} ({var_HighestMark})")
print(f"  Lowest Score  : {var_LowestSubj} ({var_LowestMark})")


print("\n--- Add New Subjects (type 'done' when finished) ---")
var_NumNewSubjects = 0  # track how many new subjects the user adds
var_Continue = True
while var_Continue:
    var_InputSubject = input("Enter subject name (or 'done' to stop): ").strip()
    if var_InputSubject.lower() == "done":
        var_Continue = False
        break
    var_InputMark = input(f"Enter marks for {var_InputSubject} (0-100): ").strip()
    try:
        var_NewMark = float(var_InputMark)
        if 0 <= var_NewMark <= 100:
            var_Subjects.append(var_InputSubject)
            var_Marks.append(int(var_NewMark))
            var_NumNewSubjects += 1
            print(f"  ✓ Added {var_InputSubject}: {int(var_NewMark)}")
        else:
            print(f"  ⚠ Warning: {var_NewMark} is out of range (must be 0–100). Not added.")
    except ValueError:
        print(f"  ⚠ Warning: '{var_InputMark}' is not a valid number. Not added.")
var_UpdatedAvg = round(sum(var_Marks) / len(var_Marks), 2)
print(f"\n  New subjects added    : {var_NumNewSubjects}")
print(f"  Updated overall avg   : {var_UpdatedAvg}")





var_ClassData = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

# Print the table header
print(f"\n{'Name':<18} | {'Average':^7} | {'Status'}")
print("-" * 40)

var_PassCount    = 0
var_FailCount    = 0
var_TopperName   = ""
var_TopperAvg    = -1    # start low so the first real average beats it
var_AllAverages  = []    # collect all averages to compute class average later

for var_StudentTuple in var_ClassData:
    var_Name     = var_StudentTuple[0]
    var_MarksArr = var_StudentTuple[1]

    # Compute this student's average and round to 2 decimal places
    var_StudentAvg = round(sum(var_MarksArr) / len(var_MarksArr), 2)
    var_AllAverages.append(var_StudentAvg)

    # Assign result status: Pass if average >= 60, else Fail
    if var_StudentAvg >= 60:
        var_Status = "Pass"
        var_PassCount += 1
    else:
        var_Status = "Fail"
        var_FailCount += 1

    # Track the class topper
    if var_StudentAvg > var_TopperAvg:
        var_TopperAvg  = var_StudentAvg
        var_TopperName = var_Name

    # Print this student's row in the table
    print(f"{var_Name:<18} | {var_StudentAvg:^7.2f} | {var_Status}")

# Print the summary below the table
print("\n  Students Passed : ", var_PassCount)
print("  Students Failed : ", var_FailCount)
print(f"  Class Topper    : {var_TopperName} ({var_TopperAvg})")

# Compute class average = average of all individual averages
var_ClassAvg = round(sum(var_AllAverages) / len(var_AllAverages), 2)
print(f"  Class Average   : {var_ClassAvg}")


# =====================================================================
# TASK 4 — String Manipulation Utility
# =====================================================================
# We take a messy essay string, strip it, and then perform various
# string operations: title case, word count, replace, split, etc.
# =====================================================================


var_EssayRaw = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strip leading and trailing whitespace — this is our base
var_CleanEssay = var_EssayRaw.strip()
print(f"\nStep 1 — Stripped Essay:\n  {var_CleanEssay}")

# Step 2: Title Case — capitalise the first letter of every word
var_TitleCaseEssay = var_CleanEssay.title()
print(f"\nStep 2 — Title Case:\n  {var_TitleCaseEssay}")

# Step 3: Count how many times "python" appears (case-insensitive)
# Since clean_essay is already lowercase after strip, .count("python") works directly
var_PythonCount = var_CleanEssay.count("python")
print(f"\nStep 3 — 'python' appears {var_PythonCount} time(s) in the essay")

# Step 4: Replace every "python" with "Python 🐍"
# clean_essay is lowercase so we directly replace the lowercase version
var_ReplacedEssay = var_CleanEssay.replace("python", "Python 🐍")
print(f"\nStep 4 — After replacing 'python':\n  {var_ReplacedEssay}")

# Step 5: Split the essay into sentences by splitting on ". " (period + space)
# This gives us a list of sentence strings
var_SentenceList = var_CleanEssay.split(". ")
print(f"\nStep 5 — Sentences list:\n  {var_SentenceList}")

# Step 6: Print each sentence numbered, adding a "." at the end if missing
print("\nStep 6 — Numbered sentences:")
for var_SentNum, var_Sentence in enumerate(var_SentenceList, start=1):
    # Add a period at the end only if it doesn't already end with one
    if not var_Sentence.endswith("."):
        var_Sentence = var_Sentence + "."
    print(f"  {var_SentNum}. {var_Sentence}")

