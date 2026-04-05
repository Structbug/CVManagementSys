from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()

app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST')
app.config['MYSQL_USER'] = os.getenv('MYSQL_USER')
app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD')
app.config['MYSQL_DB'] = os.getenv('MYSQL_DB')

mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # Get personal information from form
    full_name = request.form['full_name']
    email = request.form['email']
    phone = request.form['phone']
    address = request.form['address']
    date_of_birth = request.form['date_of_birth']

    # Get education information from form
    degree = request.form['degree']
    institution = request.form['institution']
    field_of_study = request.form['field_of_study']
    start_year = request.form['start_year']
    end_year = request.form['end_year']
    grade = request.form['grade']

    # Get experience information from form
    job_title = request.form['job_title']
    company = request.form['company']
    location = request.form['location']
    exp_start_year = request.form['exp_start_year']
    exp_end_year = request.form['exp_end_year']

    # Get skills information from form
    skill_name = request.form['skill_name']
    category = request.form['category']
    proficiency_level = request.form['proficiency_level']

    # Get project information from form
    title = request.form['title']
    description = request.form['description']
    tech_used = request.form['tech_used']
    year = request.form['year']

    # Save to database
    cursor = mysql.connection.cursor()

    # Insert into person table first
    cursor.execute("INSERT INTO person (full_name, email, phone, address, date_of_birth) VALUES (%s, %s, %s, %s, %s)",
                   (full_name, email, phone, address, date_of_birth))
    
    # Get the person_id that was just created
    person_id = cursor.lastrowid

    # Insert into remaining tables using that person_id
    cursor.execute("INSERT INTO education (person_id, degree, institution, field_of_study, start_year, end_year, grade) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                   (person_id, degree, institution, field_of_study, start_year, end_year, grade))

    cursor.execute("INSERT INTO experience (person_id, job_title, company, location, start_year, end_year) VALUES (%s, %s, %s, %s, %s, %s)",
                   (person_id, job_title, company, location, exp_start_year, exp_end_year))

    cursor.execute("INSERT INTO skills (person_id, skill_name, category, proficiency_level) VALUES (%s, %s, %s, %s)",
                   (person_id, skill_name, category, proficiency_level))

    cursor.execute("INSERT INTO projects (person_id, title, description, tech_used, year) VALUES (%s, %s, %s, %s, %s)",
                   (person_id, title, description, tech_used, year))

    # Commit and close
    mysql.connection.commit()
    cursor.close()

    return render_template('success.html', data=request.form)
if __name__ == '__main__':
    app.run(debug=True)