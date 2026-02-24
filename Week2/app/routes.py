from flask import render_template
from app import app
@app.route('/')
def home():
    return "Hello from week 2!"
@app.route('/index')
def index():
    user = {'username': 'Oscar Wilde'}
    labclasses = [
        {
            'weekno': 'one',
            'content': 'Getting started with Flask!'
        },
        {
            'weekno': 'two',
            'content': 'Template Inheritance!'
        }
    ]
    return render_template('index.html', pagetitle='Lab TWO', user=user,
                           labclasses=labclasses)
@app.route('/labs')
def labs():
    return render_template('labs.html', pagetitle='Labs')
@app.route('/ca')
def ca():
    return render_template('ca.html')
