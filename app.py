from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import pyotp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'iam-simulation-secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///iam_directory.db'

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(60), nullable=False)
    totp_secret = db.Column(db.String(32), nullable=False) 
    role = db.Column(db.String(10), default='User')         
    is_active = db.Column(db.Boolean, default=True)         

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Redirects the base URL (127.0.0.1:5000) to the register page
@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if User.query.filter_by(username=username).first():
            flash('Username exists!', 'danger')
            return redirect(url_for('register'))
        hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
        secret = pyotp.random_base32()
        new_user = User(username=username, password_hash=hashed_pw, totp_secret=secret)
        db.session.add(new_user)
        db.session.commit()
        flash(f'Identity Created! YOUR SECRET: {secret}', 'success')
        return redirect(url_for('login'))
    return render_template('index.html', view='register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form.get('username')).first()
        if user and bcrypt.check_password_hash(user.password_hash, request.form.get('password')):
            session['mfa_user_id'] = user.id
            return redirect(url_for('mfa'))
        flash('Authentication Failed', 'danger')
    return render_template('index.html', view='login')

@app.route('/mfa', methods=['GET', 'POST'])
def mfa():
    if 'mfa_user_id' not in session: return redirect(url_for('login'))
    if request.method == 'POST':
        user = User.query.get(session['mfa_user_id'])
        if pyotp.TOTP(user.totp_secret).verify(request.form.get('token')):
            login_user(user)
            session.pop('mfa_user_id')
            return redirect(url_for('dashboard'))
        flash('Invalid Token', 'danger')
    return render_template('index.html', view='mfa')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('index.html', view='dashboard')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)