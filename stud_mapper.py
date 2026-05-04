#  Get-Content .\BDA_codes\student_marks.csv | python .\BDA_codes\stud_mapper.py | sort | python .\BDA_codes\stud_reducer.py
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("student_id"):
        continue
    student_id, _, marks = line.split(",")
    print(f"{student_id}\t{marks}")
