from flask import Blueprint, render_template, request, redirect, url_for, session
import flask_login
import secrets

auth = Blueprint("auth", __name__)

auth.secret_key = secrets.token_urlsafe(32)
#instantiate login manager
login_manager = flask_login.LoginManager()

login_manager.init_app(auth)

#database
users = {'foo@bar.tld': {'password': 'secret'}}

class User(flask_login.UserMixin):
    pass

@login_manager.user_loader
def user_loader(id):
    if id not in users:
        return
    
    user = User()


@app.route('/login', methods=['GET', 'POST'])
def login():
    if flask.request.method == 'GET':
        return '''
               <form action='login' method='POST'>
                <input type='text' name='email' id='email' placeholder='email'/>
                <input type='password' name='password' id='password' placeholder='password'/>
                <input type='submit' name='submit'/>
               </form>
               '''