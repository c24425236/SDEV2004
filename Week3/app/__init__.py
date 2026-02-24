from flask import Flask
from flask_babel import Babel
app = Flask(__name__)
# get_locale: a function which at the moment returns a 2 letter string
# code for a locale
def get_locale():
    return 'nl'
#Hook Babel into your app - pass the app to Babel and pass the locale
#returned by get_locale to it – this will indicate translations to use
babel = Babel(app, locale_selector=get_locale)
from app import routes
