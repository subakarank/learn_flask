from flask import Blueprint

home_bp = Blueprint('home', __name__)

@home_bp.route('/')
def home_page():
    return "this is my home page"