
from flask import Flask, request, render_template
import re

app = Flask(__name__)

@app.route("/", methods=['GET', 'POST'])

def index():
    return render_template('index.html')

@app.route("/regex", methods=['POST'])
def regex():
    test_string = request.form["test_string"]
    regex_pattern = request.form["regex_pattern"]

    try:
        matches = re.findall(regex_pattern, test_string)
        error = None
    except re.error as e:
        matches = []
        error = f"Regex Error: {str(e)}"

    return render_template('index.html', matches=matches, error=error, test_string=test_string, regex_pattern=regex_pattern)



@app.route("/validate_email", methods=['GET', 'POST'])
def validate_email():
    email = ''
    result = ''

    if request.method == 'POST':
        email = request.form['email']
        # Basic regex for email validation
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
        if re.match(pattern, email):
            result = 'Valid Email ✅'
        else:
            result = 'Invalid Email ❌'

    return render_template('validate_email.html', email=email, result=result)



if __name__ == "__main__":
    app.run(debug=True)
