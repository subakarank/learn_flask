from flask import Flask 
from users import users_bp
from home import home_bp


app = Flask(__name__)
app.register_blueprint(home_bp, url_prefix="/")
app.register_blueprint(users_bp, url_prefix="/users") 











