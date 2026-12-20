from internship_manager.manager import InternshipManager


manager = InternshipManager()


def separator():
    print("-" * 70)


def show_students():
    separator()
    print("REGISTERED STUDENTS")
    separator()

    if not manager.students:
        print("No students registered.")
        return

    for student in manager.students:
        print(
            f"ID: {student['id']} | {student['name']} | "
            f"Roll No: {student['roll_number']}"
        )
        print(
            f"Course: {student['course']} | Year: {student['year']} | "
            f"Status: {student['status']}"
        )


def show_companies():
    separator()
    print("REGISTERED COMPANIES")
    separator()

    if not manager.companies:
        print("No companies registered.")
        return

    for company in manager.companies:
        print(
            f"ID: {company['id']} | {company['name']} | "
            f"Industry: {company['industry']}"
        )
        print(
            f"Location: {company['location']} | "
            f"Status: {company['status']}"
        )


def show_internships():
    separator()
    print("INTERNSHIP OPPORTUNITIES")
    separator()

    if not manager.internships:
        print("No internships available.")
        return

    companies = {
        company["id"]: company["name"]
        for company in manager.companies
    }

    for internship in manager.internships:
        company_name = companies.get(
            internship["company_id"], "Unknown"
        )

        print(
            f"ID: {internship['id']} | "
            f"Position: {internship['title']}"
        )
        print(
            f"Company: {company_name} | "
            f"Domain: {internship['domain']}"
        )
        print(
            f"Stipend: Rs. {internship['stipend']:.2f} | "
            f"Duration: {internship['start_date']} to "
            f"{internship['end_date']}"
        )
        print(
            f"Eligibility: {internship['eligibility']} | "
            f"Status: {internship['status']}"
        )
        separator()


def show_applications():
    separator()
    print("STUDENT INTERNSHIP APPLICATIONS")
    separator()

    if not manager.applications:
        print("No applications found.")
        return

    students = {
        student["id"]: student["name"]
        for student in manager.students
    }

    internships = {
        internship["id"]: internship["title"]
        for internship in manager.internships
    }

    for application in manager.applications:
        print(
            f"Application ID: {application['id']} | "
            f"Student: {students.get(application['student_id'], 'Unknown')}"
        )
        print(
            f"Internship: "
            f"{internships.get(application['internship_id'], 'Unknown')}"
        )
        print(
            f"Applied: {application['application_date']} | "
            f"Status: {application['status']}"
        )
        print(
            f"Joining: {application['joining_date']} | "
            f"Completion: {application['completion_date']}"
        )
        separator()


def add_student():
    student = manager.add_student(
        input("Student name: "),
        input("Roll number: "),
        input("Course: "),
        input("Academic year: "),
        input("Email: ")
    )

    print(f"Student registered successfully. ID: {student['id']}")


def update_student():
    show_students()
    student_id = input("Enter student ID: ").strip()

    student = next(
        (item for item in manager.students if item["id"] == student_id),
        None
    )

    if not student:
        raise ValueError("Student not found.")

    manager.update_student(
        student_id,
        input(f"Name [{student['name']}]: ") or student["name"],
        input(
            f"Roll number [{student['roll_number']}]: "
        ) or student["roll_number"],
        input(f"Course [{student['course']}]: ") or student["course"],
        input(f"Year [{student['year']}]: ") or student["year"],
        input(f"Email [{student['email']}]: ") or student["email"]
    )

    print("Student updated successfully.")


def deactivate_student():
    show_students()
    student_id = input("Enter student ID: ").strip()

    manager.deactivate_student(student_id)
    print("Student deactivated successfully.")


def add_company():
    company = manager.add_company(
        input("Company name: "),
        input("Industry: "),
        input("Location: "),
        input("Contact email: ")
    )

    print(f"Company registered successfully. ID: {company['id']}")


def deactivate_company():
    show_companies()
    company_id = input("Enter company ID: ").strip()

    manager.deactivate_company(company_id)
    print("Company deactivated successfully.")


def add_internship():
    show_companies()

    internship = manager.add_internship(
        input("Company ID: ").strip(),
        input("Internship title: "),
        input("Domain: "),
        input("Description: "),
        input("Monthly stipend: "),
        input("Start date (YYYY-MM-DD): "),
        input("End date (YYYY-MM-DD): "),
        input("Eligibility criteria: ")
    )

    print(
        f"Internship opportunity added successfully. "
        f"ID: {internship['id']}"
    )


def change_internship_status():
    show_internships()

    internship_id = input("Enter internship ID: ").strip()
    status = input("New status (Open/Closed): ")

    internship = manager.update_internship_status(
        internship_id, status
    )

    print(f"Internship status updated to {internship['status']}.")


def search_internships():
    keyword = input("Enter title, domain, or keyword: ")
    results = manager.search_internships(keyword)

    separator()
    print("SEARCH RESULTS")
    separator()

    if not results:
        print("No matching internship opportunities found.")
        return

    companies = {
        company["id"]: company["name"]
        for company in manager.companies
    }

    for internship in results:
        print(
            f"ID: {internship['id']} | "
            f"{internship['title']}"
        )
        print(
            f"Company: "
            f"{companies.get(internship['company_id'], 'Unknown')} | "
            f"Domain: {internship['domain']}"
        )
        print(f"Stipend: Rs. {internship['stipend']:.2f}")
        print(f"Eligibility: {internship['eligibility']}")
        separator()


def apply_for_internship():
    show_students()
    show_internships()

    application = manager.apply_for_internship(
        input("Student ID: ").strip(),
        input("Internship ID: ").strip()
    )

    print(
        f"Application submitted successfully. "
        f"Application ID: {application['id']}"
    )


def change_application_status():
    show_applications()

    application_id = input("Application ID: ").strip()
    status = input(
        "New status (Selected/Rejected/Joined/Completed): "
    )
    remarks = input("Remarks: ")

    application = manager.update_application_status(
        application_id,
        status,
        remarks
    )

    print(
        f"Application status updated to {application['status']}."
    )


def student_history():
    show_students()

    student_id = input("Enter student ID: ").strip()
    history = manager.get_student_applications(student_id)

    separator()
    print("STUDENT APPLICATION HISTORY")
    separator()

    if not history:
        print("No application history found.")
        return

    internships = {
        internship["id"]: internship["title"]
        for internship in manager.internships
    }

    for application in history:
        print(
            f"Application ID: {application['id']} | "
            f"Internship: "
            f"{internships.get(application['internship_id'], 'Unknown')}"
        )
        print(
            f"Date: {application['application_date']} | "
            f"Status: {application['status']}"
        )
        print(f"Remarks: {application['remarks']}")
        separator()


def show_ongoing():
    records = manager.get_ongoing_internships()

    separator()
    print("ONGOING INTERNSHIPS")
    separator()

    if not records:
        print("No ongoing internships found.")
        return

    students = {
        student["id"]: student["name"]
        for student in manager.students
    }

    internships = {
        internship["id"]: internship["title"]
        for internship in manager.internships
    }

    for application in records:
        print(
            f"Student: {students.get(application['student_id'], 'Unknown')} | "
            f"Internship: "
            f"{internships.get(application['internship_id'], 'Unknown')}"
        )
        print(f"Joining Date: {application['joining_date']}")


def dashboard():
    summary = manager.get_summary()

    separator()
    print("INTERNSHIP MANAGEMENT DASHBOARD")
    separator()

    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def export_report():
    path = manager.export_report()
    print(f"CSV report exported successfully: {path}")


def main():
    actions = {
        "1": add_student,
        "2": show_students,
        "3": update_student,
        "4": deactivate_student,
        "5": add_company,
        "6": show_companies,
        "7": deactivate_company,
        "8": add_internship,
        "9": show_internships,
        "10": change_internship_status,
        "11": search_internships,
        "12": apply_for_internship,
        "13": show_applications,
        "14": change_application_status,
        "15": student_history,
        "16": show_ongoing,
        "17": dashboard,
        "18": export_report
    }

    options = [
        "Register Student",
        "View Students",
        "Update Student",
        "Deactivate Student",
        "Register Company",
        "View Companies",
        "Deactivate Company",
        "Add Internship Opportunity",
        "View Internship Opportunities",
        "Update Internship Status",
        "Search Internships",
        "Apply for Internship",
        "View All Applications",
        "Update Application Status",
        "View Student Application History",
        "View Ongoing Internships",
        "Dashboard Summary",
        "Export CSV Report"
    ]

    while True:
        print("\n")
        separator()
        print("DIGITAL STUDENT INTERNSHIP MANAGEMENT SYSTEM")
        separator()

        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Thank you for using the system.")
            break

        action = actions.get(choice)

        if action is None:
            print("Invalid choice. Please try again.")
            continue

        try:
            action()
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    main()
