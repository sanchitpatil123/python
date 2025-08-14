
students = []
grades = []

def add_student(name, grade):
    students.append(name)
    grades.append(grade)
    print(f"Added {name} with grade {grade}.")

def update_grade(name, new_grade):
    if name in students:
        index = students.index(name)
        grades[index] = new_grade
        print(f"Updated {name}'s grade to {new_grade}.")
    else:
        print(f"Student {name} not found.")

def remove_student(name):
    if name in students:
        index = students.index(name)
        students.pop(index)
        grades.pop(index)
        print(f"Removed {name} from the list.")
    else:
        print(f"Student {name} not found.")

def average_grade():
    if grades:
        avg = sum(grades) / len(grades)
        print(f"Average grade: {avg:.2f}")
    else:
        print("No grades available to calculate average.")

def display_highest_lowest():
    if grades:
        highest = max(grades)
        lowest = min(grades)
        print(f"Highest grade: {highest}")
        print(f"Lowest grade: {lowest}")
    else:
        print("No grades available to display.")

# Example usage:
add_student("ranjit", 85)
add_student("vijay", 90)
update_grade("ranjit", 95.23)
remove_student("vijay")
average_grade()
display_highest_lowest()