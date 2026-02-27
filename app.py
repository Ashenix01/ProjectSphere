from flask import Flask, render_template,request,redirect,url_for
import api
from db import Database

app = Flask(__name__)

dbo = Database()
@app.route('/')
def login():
    return render_template('home.html')

@app.route('/login')
def index():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/addproject')
def addProject():
    return render_template('addProject.html')

@app.route('/perform_registration', methods=['POST'])
def perform_registration():
    # Basic information
    name = request.form.get('user_ka_name')
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')
    phone = request.form.get('user_ka_phone')
    
    # New fields from the form
    sex = request.form.get('Sex')
    
    # Date of birth fields
    day = request.form.get('Day')
    month = request.form.get('Month')
    year = request.form.get('Year')
    
    # Languages known (checkboxes - returns list of selected values)
    languages_known = request.form.getlist('languages_known')
    languages_str = ", ".join(languages_known) if languages_known else ""

    
    
    address = request.form.get('user_ka_address')

    # Validate required fields
    if not all([name, email, password, phone, sex, day, month, year, address]):
        return render_template('registration.html', message="Please fill all required fields")
    
    
    dob = f"{day} {month} {year}"
    
    
    response = dbo.insert(name, email, password, phone, sex, dob, languages_str, address)

    if response:
        return render_template('login.html', message="Registration Successful. Kindly login to proceed")
    else:
        return render_template('registration.html', message="Email already exists")
    

@app.route('/perform_login', methods=['post'])
def perform_login():
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')

    response = dbo.search(email, password)

    if response:
        return redirect('/profile')
    else:
        return render_template('login.html', message='incorrect email/password')

@app.route('/profile')
def profile():
    return render_template('profile.html')


@app.route('/ner')
def ner():
    return render_template('ner.html', flag=False)

@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html')

@app.route('/perform_ner',methods=['post'])
def perform_ner():
    text = request.form.get('ner_text')
    response = api.nerAPI(text)
    return render_template('ner.html', result=response, textInput=text, flag=True)

app.run(debug=True)