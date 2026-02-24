from flask import render_template
from app import app


@app.route('/')
def home():
    return "Hello from week 3!"


@app.route('/index')
def index():
    return render_template('index.html', pagetitle='labs')
