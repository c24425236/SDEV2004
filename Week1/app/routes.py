from flask import render_template
from app import app
@app.route('/')
def home():
    return "Hello from week 1"
@app.route('/index')
def index():
    user = {'username': 'Oscar'}
    return render_template('index.html', user=user)
