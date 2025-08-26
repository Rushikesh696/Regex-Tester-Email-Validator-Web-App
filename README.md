# Regex-Tester-Email-Validator-Web-App

### Problem Statement

The objective of this project is to replicate the core functionality of the popular website regex101.com
The application allows users to input a test string and a regular expression (regex), then displays all the matches found within the string. Additionally, the app provides an email validation feature to check if a given email address is valid based on regex.

### Objective

Build a web application using Flask that supports regex matching on user input text.

Display all matches found for the provided regex pattern.

Validate email addresses through a dedicated feature.

Provide a clean and simple user interface to facilitate learning and testing regex.

Optionally deploy the app on AWS Cloud.

### Features

Regex Tester:
Users can input any text and a regex pattern, then submit the form to see all matching results.

Email Validator:
A separate page allows users to input an email address and check its validity using regex.

Error Handling:
Gracefully handles invalid regex patterns and displays appropriate error messages.

### Tools & Technologies Used

Python 3.x — Programming language for backend logic.

Flask — Lightweight Python web framework used to create routes and render templates.

Jinja2 — Flask’s templating engine for dynamic HTML rendering.

re (Regex module) — Python’s standard library module for regex operations.

HTML/CSS — For structuring and styling the user interface.

(Optional) AWS Cloud — For deployment in a cloud environment.

### Purpose & Usefulness

Learning Regex:
Regex syntax can be complicated. This app provides a simple interface for users to experiment with regex patterns on custom text, accelerating the learning process.

Quick Testing:
Developers can quickly validate regex patterns before integrating them into their projects.

Email Validation:
The built-in email validator helps verify if an email input conforms to standard formats, useful for frontend validation demos or learning.

### Regex Tester

Navigate to the home page (/).

Enter your test string in the text area.

Enter your regex pattern in the input box.

Submit the form to view all matches below.

### Email Validator

Click the link to the email validation page or navigate to /validate_email.

Enter an email address.

Submit the form to see if the email is valid or invalid.

### Why Use This App?

🔍 1. To Learn and Practice Regular Expressions

Regular expressions are powerful but hard to master.
This app gives learners an easy way to:
Type a test string.
Write a regex pattern.
See the results instantly.
It’s much easier and faster than writing a full Python script just to test a pattern.

⚙️ 2. To Test and Debug Regex Patterns

Even experienced developers use tools like regex101.com to test their patterns.
This app is like a personal offline version of that — no internet required.
Helps debug patterns before adding them to production code.

📬 3. To Validate Email Inputs

The email validation page helps:
Check if an email is syntactically valid.
Learn how regex is used for common input validation tasks.
Useful for frontend/backend developers working on forms.

🌐 4. To Build Regex Skills for Real Projects

Regex is used in:
Log parsing
Data scraping
Input validation
Search engines
This app gives you a practical playground to master those skills.

🧪 5. Safe Environment for Experimentation

Mistyped regex can crash apps or give unexpected results.
This app isolates that testing into a safe, forgiving environment with error handling.

🎓 6. Ideal for Students, Instructors, and Interviewees

Students can experiment with assignments.
Instructors can demo regex live in class.
Interviewees can prepare for coding challenges involving pattern matching.

### Who Should Use This App?

User Type	Benefit
Beginner	Learn regex with instant feedback
Developer	Debug regex without writing full code
QA/Testers	Validate patterns for test automation
Students	Practice pattern matching tasks
Form Builders	Use the email validator as a live demo

### Conclusion

This project provides a practical tool for experimenting with regular expressions and validating email addresses through a user-friendly web interface. It supports developers and learners by offering immediate feedback on regex patterns, making complex string pattern matching easier to understand. With potential for cloud deployment, it can be scaled for broader accessibility and collaboration.
