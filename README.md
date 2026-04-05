# CV Management System

A web-based database application to collect and store CV information.
Built as part of ENCT 301 - Database Management System course.

## Tech Stack
- Frontend: HTML, CSS
- Backend: Python Flask
- Database: MySQL

## Setup Instructions

1. Clone the repository
2. Install dependencies:
   pip3 install flask flask-mysqldb python-dotenv
3. Create a MySQL database called cv_management
4. Create a .env file with your database credentials:
   MYSQL_HOST=localhost
   MYSQL_USER=your_user
   MYSQL_PASSWORD=your_password
   MYSQL_DB=cv_management
5. Run the app:
   python3 app.py
6. Visit http://localhost:5000