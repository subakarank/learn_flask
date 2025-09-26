from flask import Blueprint, url_for, render_template, request, redirect 
from users.models import users

users_bp = Blueprint('users', __name__, template_folder='../templates/users')

@users_bp.get('/')
def list_users():
    return render_template('list.html', users = users)

@users_bp.get('/create')
def show_create_form():
   return render_template('create.html')


@users_bp.post('/create')
def handle_create_form():
   name = request.form.get('name')
   email = request.form.get('email')
   print(name, email)
   if name and email: 
        users.append({
         'id' : len(users) + 1 ,
         'name': name,
         'email': email
        })
        return redirect(url_for('users.list_users'))
   return render_template('create.html')
 

@users_bp.get('/edit/<int:user_id>')
def show_edit_form(user_id):
   # user = None
   # for u in users: 
   #     if u['id'] == user_id:
   #         user = u
   #         break
   user = next((u for u in users if u['id'] == user_id), None)
   if not user:
      return redirect(url_for('users.list_users')) 
   return render_template('edit.html', user = user)  

@users_bp.post('/edit/<int:user_id>')
def handle_edit_form(user_id):  
   pass 




