# # Student Management System
# # By Omkar 😊
#
# import os
#
# FILENAME = "students.txt"
#
# # Function to add a new student
# def add_student():
#     roll = input("Enter Roll Number: ")
#     name = input("Enter Name: ")
#     course = input("Enter Course: ")
#     marks = input("Enter Marks: ")
#
#     with open(FILENAME, "a") as f:
#         f.write(f"{roll},{name},{course},{marks}\n")
#     print("✅ Student added successfully!\n")
#
# # Function to display all students
# def display_students():
#     if not os.path.exists(FILENAME):
#         print("❌ No records found!\n")
#         return
#     with open(FILENAME, "r") as f:
#         data = f.readlines()
#         if not data:
#             print("❌ No records found!\n")
#             return
#         print("\n--- Student Records ---")
#         print("Roll\tName\tCourse\tMarks")
#         for line in data:
#             roll, name, course, marks = line.strip().split(",")
#             print(f"{roll}\t{name}\t{course}\t{marks}")
#         print()
#
# # Function to search for a student
# def search_student():
#     roll = input("Enter Roll Number to search: ")
#     found = False
#     with open(FILENAME, "r") as f:
#         for line in f:
#             r, name, course, marks = line.strip().split(",")
#             if r == roll:
#                 print(f"\nFound Student:\nRoll: {r}\nName: {name}\nCourse: {course}\nMarks: {marks}\n")
#                 found = True
#                 break
#     if not found:
#         print("❌ Student not found!\n")
#
# # Function to update a student record
# def update_student():
#     roll = input("Enter Roll Number to update: ")
#     updated = False
#     if not os.path.exists(FILENAME):
#         print("❌ No records found!\n")
#         return
#     with open(FILENAME, "r") as f:
#         data = f.readlines()
#     with open(FILENAME, "w") as f:
#         for line in data:
#             r, name, course, marks = line.strip().split(",")
#             if r == roll:
#                 print("Enter new details:")
#                 name = input("Enter Name: ")
#                 course = input("Enter Course: ")
#                 marks = input("Enter Marks: ")
#                 f.write(f"{r},{name},{course},{marks}\n")
#                 updated = True
#             else:
#                 f.write(line)
#     if updated:
#         print("✅ Student updated successfully!\n")
#     else:
#         print("❌ Student not found!\n")
#
# # Function to delete a student record
# def delete_student():
#     roll = input("Enter Roll Number to delete: ")
#     deleted = False
#     if not os.path.exists(FILENAME):
#         print("❌ No records found!\n")
#         return
#     with open(FILENAME, "r") as f:
#         data = f.readlines()
#     with open(FILENAME, "w") as f:
#         for line in data:
#             r, name, course, marks = line.strip().split(",")
#             if r != roll:
#                 f.write(line)
#             else:
#                 deleted = True
#     if deleted:
#         print("✅ Student deleted successfully!\n")
#     else:
#         print("❌ Student not found!\n")
#
# # Main menu
# def main_menu():
#     while True:
#         print("====== Student Management System ======")
#         print("1. Add Student")
#         print("2. Display Students")
#         print("3. Search Student")
#         print("4. Update Student")
#         print("5. Delete Student")
#         print("6. Exit")
#         print("=======================================")
#
#         choice = input("Enter your choice (1-6): ")
#
#         if choice == '1':
#             add_student()
#         elif choice == '2':
#             display_students()
#         elif choice == '3':
#             search_student()
#         elif choice == '4':
#             update_student()
#         elif choice == '5':
#             delete_student()
#         elif choice == '6':
#             print("👋 Exiting... Have a great day!")
#             break
#         else:
#             print("❌ Invalid choice! Try again.\n")
#
# if __name__ == "__main__":
#     main_menu()
#
