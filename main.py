from student import Student

while True:
    print("\nStudent Management System\n")
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Update marks")
    print("5. Delete student")
    print("6. Show topper")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        Student.add_student()
    elif choice == "2":
        Student.view_students()
    elif choice == "3":
        Student.search_student()
    elif choice == "4":
        Student.update_marks()
    elif choice == "5":
        Student.delete_student()
    elif choice == "6":
        Student.show_topper()
    elif choice == "7":
        print("Exiting......")
        break
    else:
        print("Invalid Choice")