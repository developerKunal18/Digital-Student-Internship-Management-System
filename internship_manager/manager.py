import csv
from datetime import date
from pathlib import Path
from uuid import uuid4

from .storage import load_data, save_data


class InternshipManager:

    def __init__(self):
        self.students = load_data("students.json")
        self.companies = load_data("companies.json")
        self.internships = load_data("internships.json")
        self.applications = load_data("applications.json")

    def _save(self, filename, records):
        save_data(filename, records)

    @staticmethod
    def _required(value, field):
        value = str(value).strip()

        if not value:
            raise ValueError(f"{field} is required.")

        return value

    @staticmethod
    def _find(records, record_id, label):
        for record in records:
            if record["id"] == record_id:
                return record

        raise ValueError(f"{label} not found.")

    @staticmethod
    def _parse_date(value):
        try:
            return date.fromisoformat(value)
        except (ValueError, TypeError):
            raise ValueError("Date must use YYYY-MM-DD format.")

    @staticmethod
    def _validate_email(email):
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Enter a valid email address.")

    @staticmethod
    def _validate_status(status):
        status = str(status).strip().title()

        allowed = {
            "Applied",
            "Selected",
            "Rejected",
            "Joined",
            "Completed"
        }

        if status not in allowed:
            raise ValueError(
                "Status must be Applied, Selected, Rejected, "
                "Joined, or Completed."
            )

        return status

    def add_student(self, name, roll_number, course, year, email):
        name = self._required(name, "Student name")
        roll_number = self._required(roll_number, "Roll number")
        course = self._required(course, "Course")
        email = self._required(email, "Email")

        self._validate_email(email)

        try:
            year = int(year)
        except (ValueError, TypeError):
            raise ValueError("Year must be a whole number.")

        if year < 1 or year > 10:
            raise ValueError("Year must be between 1 and 10.")

        if any(
            student["roll_number"].lower() == roll_number.lower()
            for student in self.students
        ):
            raise ValueError("Roll number already registered.")

        if any(
            student["email"].lower() == email.lower()
            for student in self.students
        ):
            raise ValueError("Email already registered.")

        student = {
            "id": uuid4().hex[:8].upper(),
            "name": name,
            "roll_number": roll_number,
            "course": course,
            "year": year,
            "email": email,
            "created_at": date.today().isoformat(),
            "status": "Active"
        }

        self.students.append(student)
        self._save("students.json", self.students)

        return student

    def update_student(self, student_id, name, roll_number,
                       course, year, email):
        student = self._find(
            self.students, student_id, "Student"
        )

        name = self._required(name, "Student name")
        roll_number = self._required(roll_number, "Roll number")
        course = self._required(course, "Course")
        email = self._required(email, "Email")

        self._validate_email(email)

        try:
            year = int(year)
        except (ValueError, TypeError):
            raise ValueError("Year must be a whole number.")

        if year < 1 or year > 10:
            raise ValueError("Year must be between 1 and 10.")

        for other in self.students:
            if other["id"] == student_id:
                continue

            if other["roll_number"].lower() == roll_number.lower():
                raise ValueError("Another student uses this roll number.")

            if other["email"].lower() == email.lower():
                raise ValueError("Another student uses this email.")

        student.update({
            "name": name,
            "roll_number": roll_number,
            "course": course,
            "year": year,
            "email": email
        })

        self._save("students.json", self.students)
        return student

    def deactivate_student(self, student_id):
        student = self._find(
            self.students, student_id, "Student"
        )

        student["status"] = "Inactive"
        self._save("students.json", self.students)

    def add_company(self, name, industry, location, contact_email):
        name = self._required(name, "Company name")
        industry = self._required(industry, "Industry")
        location = self._required(location, "Location")
        contact_email = self._required(
            contact_email, "Contact email"
        )

        self._validate_email(contact_email)

        if any(
            company["name"].lower() == name.lower()
            for company in self.companies
        ):
            raise ValueError("Company already registered.")

        company = {
            "id": uuid4().hex[:8].upper(),
            "name": name,
            "industry": industry,
            "location": location,
            "contact_email": contact_email,
            "status": "Active",
            "created_at": date.today().isoformat()
        }

        self.companies.append(company)
        self._save("companies.json", self.companies)

        return company

    def deactivate_company(self, company_id):
        company = self._find(
            self.companies, company_id, "Company"
        )

        company["status"] = "Inactive"
        self._save("companies.json", self.companies)

    def add_internship(
        self, company_id, title, domain, description,
        stipend, start_date, end_date, eligibility
    ):
        company = self._find(
            self.companies, company_id, "Company"
        )

        if company["status"] != "Active":
            raise ValueError("Cannot add an internship for an inactive company.")

        title = self._required(title, "Internship title")
        domain = self._required(domain, "Domain")
        description = self._required(description, "Description")
        eligibility = self._required(eligibility, "Eligibility")

        try:
            stipend = float(stipend)
        except (ValueError, TypeError):
            raise ValueError("Stipend must be numeric.")

        if stipend < 0:
            raise ValueError("Stipend cannot be negative.")

        start = self._parse_date(start_date)
        end = self._parse_date(end_date)

        if end < start:
            raise ValueError("End date cannot be before start date.")

        internship = {
            "id": uuid4().hex[:8].upper(),
            "company_id": company_id,
            "title": title,
            "domain": domain,
            "description": description,
            "stipend": round(stipend, 2),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "eligibility": eligibility,
            "status": "Open",
            "created_at": date.today().isoformat()
        }

        self.internships.append(internship)
        self._save("internships.json", self.internships)

        return internship

    def update_internship_status(self, internship_id, status):
        internship = self._find(
            self.internships, internship_id, "Internship"
        )

        status = str(status).strip().title()

        if status not in {"Open", "Closed"}:
            raise ValueError("Status must be Open or Closed.")

        if status == "Closed" and any(
            application["internship_id"] == internship_id
            and application["status"] in {"Applied", "Selected"}
            for application in self.applications
        ):
            raise ValueError(
                "Resolve pending applications before closing this internship."
            )

        internship["status"] = status
        self._save("internships.json", self.internships)

        return internship

    def apply_for_internship(self, student_id, internship_id):
        student = self._find(
            self.students, student_id, "Student"
        )
        internship = self._find(
            self.internships, internship_id, "Internship"
        )
        company = self._find(
            self.companies, internship["company_id"], "Company"
        )

        if student["status"] != "Active":
            raise ValueError("Inactive students cannot apply.")

        if internship["status"] != "Open":
            raise ValueError("This internship is not open.")

        if company["status"] != "Active":
            raise ValueError("The company is inactive.")

        if self._parse_date(internship["end_date"]) < date.today():
            raise ValueError("The internship application period has ended.")

        if any(
            application["student_id"] == student_id
            and application["internship_id"] == internship_id
            for application in self.applications
        ):
            raise ValueError("Student has already applied for this internship.")

        application = {
            "id": uuid4().hex[:8].upper(),
            "student_id": student_id,
            "internship_id": internship_id,
            "application_date": date.today().isoformat(),
            "status": "Applied",
            "joining_date": None,
            "completion_date": None,
            "remarks": ""
        }

        self.applications.append(application)
        self._save("applications.json", self.applications)

        return application

    def update_application_status(
        self, application_id, new_status, remarks=""
    ):
        application = self._find(
            self.applications, application_id, "Application"
        )

        new_status = self._validate_status(new_status)
        remarks = str(remarks).strip()

        current_status = application["status"]

        allowed_transitions = {
            "Applied": {"Selected", "Rejected"},
            "Selected": {"Rejected", "Joined"},
            "Joined": {"Completed"},
            "Rejected": set(),
            "Completed": set()
        }

        if new_status not in allowed_transitions[current_status]:
            raise ValueError(
                f"Cannot change status from {current_status} "
                f"to {new_status}."
            )

        if new_status == "Joined":
            internship = self._find(
                self.internships,
                application["internship_id"],
                "Internship"
            )

            if self._parse_date(internship["end_date"]) < date.today():
                raise ValueError(
                    "Cannot join an internship that has already ended."
                )

            application["joining_date"] = date.today().isoformat()

        if new_status == "Completed":
            application["completion_date"] = date.today().isoformat()

        application["status"] = new_status
        application["remarks"] = remarks

        self._save("applications.json", self.applications)
        return application

    def search_internships(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return self.get_open_internships()

        return [
            internship for internship in self.internships
            if internship["status"] == "Open"
            and (
                keyword in internship["title"].lower()
                or keyword in internship["domain"].lower()
                or keyword in internship["description"].lower()
                or keyword in internship["eligibility"].lower()
            )
        ]

    def get_open_internships(self):
        return [
            internship for internship in self.internships
            if internship["status"] == "Open"
            and self._parse_date(internship["end_date"]) >= date.today()
        ]

    def get_student_applications(self, student_id):
        self._find(self.students, student_id, "Student")

        return [
            application for application in self.applications
            if application["student_id"] == student_id
        ]

    def get_applications_by_status(self, status):
        status = self._validate_status(status)

        return [
            application for application in self.applications
            if application["status"] == status
        ]

    def get_ongoing_internships(self):
        today = date.today()

        return [
            application for application in self.applications
            if application["status"] == "Joined"
            and self._parse_date(application["joining_date"]) <= today
            and self._parse_date(
                self._find(
                    self.internships,
                    application["internship_id"],
                    "Internship"
                )["end_date"]
            ) >= today
        ]

    def get_summary(self):
        return {
            "total_students": len(self.students),
            "active_students": sum(
                student["status"] == "Active"
                for student in self.students
            ),
            "total_companies": len(self.companies),
            "active_companies": sum(
                company["status"] == "Active"
                for company in self.companies
            ),
            "total_internships": len(self.internships),
            "open_internships": len(self.get_open_internships()),
            "total_applications": len(self.applications),
            "selected_applications": len(
                self.get_applications_by_status("Selected")
            ),
            "ongoing_internships": len(self.get_ongoing_internships()),
            "completed_internships": len(
                self.get_applications_by_status("Completed")
            )
        }

    def export_report(self):
        reports_dir = (
            Path(__file__).resolve().parent.parent / "reports"
        )
        reports_dir.mkdir(parents=True, exist_ok=True)

        file_path = reports_dir / "internship_application_report.csv"

        students = {
            student["id"]: student for student in self.students
        }
        companies = {
            company["id"]: company for company in self.companies
        }
        internships = {
            internship["id"]: internship
            for internship in self.internships
        }

        fields = [
            "application_id",
            "student_name",
            "roll_number",
            "course",
            "company",
            "internship_title",
            "domain",
            "application_date",
            "status",
            "joining_date",
            "completion_date",
            "remarks"
        ]

        with file_path.open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for application in self.applications:
                student = students.get(
                    application["student_id"], {}
                )
                internship = internships.get(
                    application["internship_id"], {}
                )
                company = companies.get(
                    internship.get("company_id"), {}
                )

                writer.writerow({
                    "application_id": application["id"],
                    "student_name": student.get("name", "Unknown"),
                    "roll_number": student.get("roll_number", ""),
                    "course": student.get("course", ""),
                    "company": company.get("name", "Unknown"),
                    "internship_title": internship.get("title", ""),
                    "domain": internship.get("domain", ""),
                    "application_date": application["application_date"],
                    "status": application["status"],
                    "joining_date": application["joining_date"] or "",
                    "completion_date": (
                        application["completion_date"] or ""
                    ),
                    "remarks": application["remarks"]
                })

        return file_path
