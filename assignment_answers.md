# Week 8 Assignment Answers – Session 24

### 1. What is the difference between GET and POST in employee_create?

GET is used when a user first opens the employee form. It displays an empty form for the user to fill in.

POST is used when the user submits the form. The submitted information is validated, and if it is valid, the employee record is saved to the database. The user is then redirected to the employee directory.

### 2. Why do we still need server-side is_valid() if the browser already checks required fields?

Server-side validation is important because browser validation can be bypassed. A user could disable browser validation or submit data through another method. The `is_valid()` method checks the submitted information on the server before it is saved to the database. This helps prevent invalid data from entering the system.

### 3. Why should employee_code not be editable on the edit form?

The employee code is a unique identifier for each employee. Allowing users to change it could cause confusion or affect the identification of employee records. Therefore, the edit form only allows users to update details such as the employee's name, department, start date and active status.