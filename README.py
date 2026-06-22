# Python Task 06 - Student Cyber Security Management System

#==================================================
#Project Title
#==================================================

#Student Cyber Security Management System

#==================================================
#Project Description
#==================================================

#The Student Cyber Security Management System is a menu-driven
#Python application developed to manage student records and
#perform basic cyber security assessments.

#The system allows users to:

#- Add Student Records
#- View Student Records
#- Search Student Records
#- Delete Student Records
#- Perform Security Assessments
#- Generate Security Reports
#- Check Password Strength
#- Generate Usernames
#- Validate User Login Credentials

#The project demonstrates the use of Python programming concepts
#such as Functions, Lists, Loops, Conditional Statements, File
#Handling, and Basic Cyber Security Features.

#==================================================
##Module 1 - Student Record Management
#==================================================

#Features:
#- Add Student
#- View Students
#- Search Student
#- Delete Student

#Logic Used:

#The system stores student information including:

#- Student ID
#- Name
##- Branch
#- Email

#The data is saved inside a text file named:

#students.txt

#Users can add new records, view all existing records,
#search records using Student ID or Name, and delete
#specific student records.

#Concepts Used:

#- Functions
#- File Handling
#- String Manipulation
#- Searching Techniques

#==================================================
#Module 2 - Security Assessment System
#==================================================

#Features:
#- MFA Status Check
##- Password Length Evaluation
#- System Update Verification
#- Antivirus Verification

#Logic Used:

#The system evaluates the cyber security practices
#followed by a student.

#Each security measure contributes 25 points.

#Security Parameters:

#- Multi-Factor Authentication (MFA)
#- Strong Password Usage
#- Updated Operating System
#- Antivirus Installation

#The total score is calculated out of 100 and a
#security rating is assigned.

#Rating Criteria:

#90 - 100 : Excellent
#70 - 89  : Good
#50 - 69  : Moderate
#Below 50 : Poor

#Concepts Used:

#- Conditional Statements
#- Score Calculation
#- Decision Making

#==================================================
#Module 3 - Report Generator
#==================================================

#Features:
#- Total Student Count
##- Security Score Summary
#- Average Security Score
#- Poor Security Rating Count

#Logic Used:

#The system generates reports based on student
#security assessment results.

#It calculates:

#- Number of Students
#- Average Security Score
#- Students with Poor Ratings

#Concepts Used:

#- Lists
#- Loops
#- Aggregation Operations
#- Data Analysis

#==================================================
#Cyber Security Feature 1
#Password Strength Checker
#==================================================

#Logic Used:

#The user enters a password.

#The system evaluates the password based on length.

#Classification:

#Length >= 12 Characters:
#Strong Password

#Length >= 8 Characters:
#Medium Password

#Length < 8 Characters:
#Weak Password

#Purpose:

#Encourages users to create stronger and more secure
#passwords.

#Concepts Used:

#- Conditional Statements
#- String Handling

#==================================================
#Cyber Security Feature 2
#Username Generator
#==================================================

#Logic Used:

#The system accepts:

#- First Name
##- Last Name
#- Birth Year

#Multiple username combinations are generated
#automatically.

#Example:

#- dhanushkumar2004
#- d.kumar
#- kumar_dhanush
#- dhanush_kumar

#Purpose:

#Demonstrates basic identity management concepts.

#Concepts Used:

#- String Manipulation
#- Indexing
#- Concatenation

#==================================================
#Cyber Security Feature 3
#Login Validation System
#==================================================

#Logic Used:

#The user enters:

#- Username
#- Password

#The system validates credentials against
#stored values.

#If credentials match:

#Login Successful

#Otherwise:

#Invalid Credentials

#Purpose:

#Demonstrates basic authentication techniques
#used in software applications.

#Concepts Used:

#- Conditional Statements
##- Authentication Logic
#- String Comparison

#==================================================
#Files Used
#==================================================

#student_security_manager.py

#Main Python Program

#students.txt

#Stores Student Records

#README.md

#Project Documentation

#Screenshots Folder

#Contains Program Execution Screenshots

#==================================================
#Learning Outcome
#==================================================

#Through this project, I learned:

#- Functions and Modular Programming
#- File Handling Operations
#- Lists and Data Processing
#- Searching and Record Management
#- Menu Driven Programming
#- Authentication Techniques
#- Password Security Concepts
#- Security Assessment Methods
#- Report Generation
#- Basic Cyber Security Practices

#==================================================
#Conclusion
#==================================================

#The Student Cyber Security Management System is a
#simple yet effective project that combines student
#record management with fundamental cyber security
#concepts.

#The project demonstrates practical implementation
#of authentication, password security, security
#assessment, reporting, and file handling using
#Python.