The College Management System is a web-based application designed to streamline interactions between HODs, Staff (Teachers), and Students in a digital educational environment. Built with Django and SQLite, this system provides separate interfaces for each role, enabling efficient management of academic activities such as attendance tracking, marks management, and leave applications.

Motivation: With the shift to digital education during COVID-19, this project bridges the gap between stakeholders by centralizing communication and administrative tasks.

Features
1. User Registration & Authentication
HOD, Staff, and Students can self-register via dedicated forms.

Role-based login system with secure password handling.

Password reset functionality.

2. HOD Interface
Manage Staff/Students: Add, update, or remove staff/student profiles.

View Attendance: Track attendance records by date, student, or course.

Send Notifications: Broadcast announcements to staff/students.

Approve/Reject Leave Requests: Review leave applications from staff/students.

3. Staff (Teacher) Interface
Update Attendance: Mark student attendance for courses.

Manage Marks: Add or edit student marks for subjects.

Apply for Leave: Submit leave requests to HOD.

View Student Details: Access student profiles and academic records.

4. Student Interface
View Attendance: Check attendance status by subject.

Check Marks: Access marks for enrolled courses.

Apply for Leave: Submit leave requests to HOD.

View Notifications: Read updates from HOD or staff.

Installation
Prerequisites
Python 3.6+

Django 3.0+

pip (Python package manager)

Usage
1. Registration
Visit http://localhost:8000/register.

Select your role (HOD/Staff/Student) and fill in details.

Log in via http://localhost:8000/login.

2. HOD Dashboard
Add Staff/Students: Navigate to "Manage Staff" or "Manage Students".

View Attendance: Filter by date, course, or student.

Send Notifications: Use the "Send Notification" form.

Review Leave Requests: Approve/reject pending leave applications.

3. Staff Dashboard
Update Attendance: Select a date, course, and mark attendance.

Add Marks: Enter marks for students in assigned subjects.

Apply for Leave: Submit a leave request with start/end dates.

4. Student Dashboard
Check Attendance: View attendance percentage per subject.

View Marks: See marks for enrolled courses.

Apply for Leave: Submit leave requests and track their status.

Database (MySQL)
The project uses MySQL as the database backend with the following configuration:
- Engine: django.db.backends.mysql
- Default port: 3306
- Configured in settings.py with database name, user credentials and host details

Models include:

CustomUser: Extends Django's AbstractUser for role-based authentication.

HOD/Staff/Student: Profile models linked to CustomUser via OneToOneField.

Attendance, Marks, LeaveRequest: Relational tables for academic data.

Testing
Superuser (Admin):

Access the admin panel at http://localhost:8000/admin.

Manage all users and records.

Test Accounts:

Create test users for HOD, Staff, and Student roles.

Log in and validate role-specific functionalities.

Notes
Scalability: For production, replace SQLite with PostgreSQL/MySQL.

Security: Use Django's built-in CSRF protection and password hashing.

Extensions: Integrate email notifications or APIs for broader functionality.