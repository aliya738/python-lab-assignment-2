"""
GradeBook Analyzer
Name: Aliya Sharma 
Date: 2025-05-12
Course: Programming for Problem Solving Using Python

This script implements:
✔ Manual entry & CSV import
✔ Mean, median, max, min functions
✔ Grade assignment (A–F)
✔ Pass/fail list comprehension
✔ CLI loop with menu
✔ Optional CSV export
"""

import csv
import statistics

# -------------------------------------------
# TASK 3 – Statistical Functions
# -------------------------------------------

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    max_student = max(marks_dict, key=marks_dict.get)
    return max_student, marks_dict[max_student]

def find_min_score(marks_dict):
    min_student = min(marks_dict, key=marks_dict.get)
    return min_student, marks_dict[min_student]


# -------------------------------------------
# TASK 4 – Grade Assignment
# -------------------------------------------

def assign_grades(marks_dict):
    grades = {}
    for name, marks in marks_dict.items():
        if marks >= 90:
            grades[name] = "A"
        elif marks >= 80:
            grades[name] = "B"
        elif marks >= 70:
            grades[name] = "C"
        elif marks >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades


def grade_distribution(grades):
    dist = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades.values():
        dist[g] += 1
    return dist


# -------------------------------------------
# TASK 5 – Pass/Fail List Comprehension
# -------------------------------------------

def get_pass_fail_lists(marks_dict):
    passed = [name for name, marks in marks_dict.items() if marks >= 40]
    failed = [name for name, marks in marks_dict.items() if marks < 40]
    return passed, failed


# -------------------------------------------
# TASK 2 – Manual Entry or CSV Import
# -------------------------------------------

def manual_input():
    marks = {}
    n = int(input("How many students? "))
    for _ in range(n):
        name = input("Enter student name: ")
        score = int(input(f"Enter marks for {name}: "))
        marks[name] = score
    return marks


def load_csv():
    marks = {}
    filename = input("Enter CSV filename (example: data.csv): ")

    try:
        with open(filename, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                name, score = row
                marks[name] = int(score)
        print("CSV loaded successfully!")
    except FileNotFoundError:
        print("File not found. Please try again.")
        return {}
    return marks


# -------------------------------------------
# TASK 6 – Formatted Table + Loop
# -------------------------------------------

def print_table(marks_dict, grades):
    print("\n================ GRADEBOOK TABLE ================\n")
    print(f"{'Name':15} {'Marks':10} {'Grade':10}")
    print("-" * 40)

    for name in marks_dict:
        print(f"{name:15} {marks_dict[name]:10} {grades[name]:10}")

    print("-" * 40)


def export_csv(marks, grades):
    filename = "gradebook_output.csv"
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Grade"])
        for name in marks:
            writer.writerow([name, marks[name], grades[name]])
    print(f"\nCSV exported successfully as {filename}\n")


# -------------------------------------------
# MAIN PROGRAM LOOP
# -------------------------------------------

def main():
    print("\n==========================================")
    print("         GRADEBOOK ANALYZER (CLI)")
    print("==========================================")

    while True:
        print("\nMENU:")
        print("1. Manual Data Entry")
        print("2. Load CSV File")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            marks = manual_input()
        elif choice == "2":
            marks = load_csv()
            if not marks:
                continue
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid input. Try again.")
            continue

        # --- Perform Analysis ---
        print("\n--- STATISTICAL SUMMARY ---")
        print(f"Average Marks: {calculate_average(marks):.2f}")
        print(f"Median Marks: {calculate_median(marks)}")

        max_name, max_score = find_max_score(marks)
        min_name, min_score = find_min_score(marks)

        print(f"Highest Score: {max_name} ({max_score})")
        print(f"Lowest Score: {min_name} ({min_score})")

        # Grades
        grades = assign_grades(marks)
        dist = grade_distribution(grades)

        print("\n--- GRADE DISTRIBUTION ---")
        for g, count in dist.items():
            print(f"{g}: {count} students")

        # Pass / Fail
        passed, failed = get_pass_fail_lists(marks)
        print("\nPassed Students:", passed)
        print("Failed Students:", failed)

        # Table
        print_table(marks, grades)

        # Export Option
        save = input("\nDo you want to export the result to CSV? (y/n): ").lower()
        if save == "y":
            export_csv(marks, grades)

        print("\nRun again? (y/n)")
        again = input("> ")
        if again.lower() != "y":
            print("Thanks for using GradeBook Analyzer!")
            break


# Run program
if __name__ == "__main__":
    main()