# HPDM172-GROUP-PROJECT
This database project was developed for the group coding assignment for the HPDM172 Computational Skills for Health and Life Sciences module. The aim of the project is to design and implement a relational hospital database using MySQL.

## Contents
- A README.md file which includes a summary of the database project.
- An Entity-relationship diagram which explains the relationships between items in the hospital database
- A SQL file called "hospital_management" containing the hospital database
- A document containing the SQL queries with a description of the purpose of each query. 
- A Team portfolio file containing our meeting agendas, minutes and an action plan.
- A file containing Python scripts used to generate data for the project.

## Hospital Database
The database contains a total of 10 tables, containing:
- 40 hospitals 
- 100 doctors
- 100 specializations for each doctor 
- 600 patients
- 20 diseases
- 30 medications
- 60 disease-medication associations
- 500 prescriptions
- 1000 appointments
- 1000 lab results

## Table content
- The hospitals table stores information on the hospital ID, name, address, no. of beds, hospital type, whether it has emergency services and its accreditation year.

- The doctors table stores the doctor's ID, their first and last name, date of birth, address, phone number, email and the hospital ID to which they belong.

- The doctorspecialization table stores the matching doctor ID to a disease ID (specialization). 

- The patients table stores patient ID, their first and last name, date of birth, address, phone number and assigned doctor ID.

- The disease table stores disease ID and disease name.

- The medication table stores the medication ID and medication name.

- The diseasemedication table stores the matching disease ID to the medication ID.

- The prescription table stores the prescription ID, patient ID, doctor ID, medication ID, and prescription date.

- The appointments table stores appointment ID, patient ID, doctor ID, appointment date, appointment reason and status.

- The labresults table stores lab result ID, patient ID, doctor ID, test type, result value, result status and test date. 

## How to use the files

### How to use the hospital management database

1. First download the hospital_management.sql file from the repository
2. Connect to your MySQL server
3. Create a new database to load the sql file
4. Exit MySQL and execute the command in the terminal: mysql -u <username> -p <database_name> < hospital_management.sql
 
### How to use Python script files
After downloading the file, you may run the Python script using your version of Python in the terminal.

### How to use SQL queries
The description of how to use each query is included in the SQL query file. Following each description is the executed query.

##Student ID
- 760084459
- 

