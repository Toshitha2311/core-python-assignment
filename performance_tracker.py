class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        self.average = sum(marks)/len(marks) if marks else 0

def calculate_averages(students_dict):
    students = [Student(name, marks) for name, marks in students_dict.items()]
    avg_marks = {s.name: round(s.average, 2) for s in students}
    topper = max(students, key=lambda s: s.average).name if students else None
    return avg_marks, topper

students = {}
print("Enter student records (type 'done' as name when finished):")
while True:
    name = input("Student Name: ").strip()
    if name.lower() == "done":
        break
    if not name:
        print("Name cannot be empty.")
        continue
    marks_input = input("Enter marks separated by spaces: ").strip()
    if not marks_input:
        print("Marks cannot be empty.")
        continue
    try:
        marks = [float(m) for m in marks_input.split()]
    except ValueError:
        print("Invalid marks! Enter numbers only.")
        continue
    students[name] = marks

averages, top = calculate_averages(students)
print(f"Average Marks: {averages}")
print(f"Top Performer: {top}")
