# Digital Student Internship Management System

A Python-based application for managing student internship
opportunities, company information, applications, selection
processes, and internship completion records.

## Features

- Student registration and management
- Company registration and management
- Internship opportunity management
- Internship domain and eligibility details
- Student internship applications
- Duplicate application prevention
- Application status tracking
- Selection and rejection management
- Internship joining and completion tracking
- Student application history
- Internship searching
- Ongoing internship tracking
- Dashboard statistics
- CSV report generation
- JSON-based data storage

## Technologies Used

- Python
- Object-Oriented Programming
- JSON
- CSV
- File Handling
- Date Handling
- Exception Handling

## Project Structure

```text
Student_Internship_Manager/
│
├── data/
│   ├── students.json
│   ├── companies.json
│   ├── internships.json
│   └── applications.json
│
├── reports/
│   └── .gitkeep
│
├── internship_manager/
│   ├── __init__.py
│   ├── storage.py
│   └── manager.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Student_Internship_Manager
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Run the application

```bash
python main.py
```

No external packages are required.

## Application Workflow

1. Register students with their academic details.
2. Register companies offering internships.
3. Add internship opportunities.
4. Enter internship domain, stipend, duration,
   and eligibility requirements.
5. Search available internship opportunities.
6. Apply students for suitable internships.
7. Update application status after selection.
8. Record joining and completion.
9. View individual student application histories.
10. Generate internship application reports.

## Example Student

- Name: Rahul Sharma
- Roll Number: 101
- Course: Computer Engineering
- Academic Year: 2
- Email: rahul@example.com

## Example Company

- Company Name: Tech Solutions
- Industry: Information Technology
- Location: Mumbai
- Contact Email: hr@example.com

## Example Internship

- Position: Python Developer Intern
- Domain: Python Development
- Stipend: 10000
- Start Date: 2027-01-10
- End Date: 2027-04-10
- Eligibility: Basic Python and SQL knowledge

Use dates appropriate to the current date when testing.

## Application Status Workflow

Applications follow this process:

```text
Applied
   |
   v
Selected
   |
   v
Joined
   |
   v
Completed
```

An application can also be rejected during the
application or selection stage.

## CSV Reports

The application generates:

```text
reports/internship_application_report.csv
```

The report includes:

- Student name
- Roll number
- Course
- Company name
- Internship position
- Internship domain
- Application date
- Application status
- Joining date
- Completion date
- Remarks

## Data Storage

The project uses JSON files:

- students.json
- companies.json
- internships.json
- applications.json

All records are stored locally.

## Future Improvements

- Student and administrator login
- Resume upload functionality
- Resume download functionality
- Automatic email notifications
- Internship certificate generation
- PDF application reports
- Department-wise placement statistics
- MySQL database integration
- Django-based web application

## Learning Outcomes

This project demonstrates Python OOP, JSON data management,
CSV reporting, date validation, exception handling,
search functionality, and application workflow management.
