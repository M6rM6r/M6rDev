from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_admin import Admin, AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length
from flask_mail import Mail, Message
from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_cors import CORS
from flask_restx import Api, Resource, fields
from graphene import ObjectType, String, Schema
from graphene_sqlalchemy import SQLAlchemyObjectType
import stripe
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration
import os
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from pydantic import BaseModel, Field, ValidationError
import openai

from models import db, Contact, Newsletter, Project, Skill, Testimonial, Analytics
from core.config import settings
from core.logger import m6r_logger

# Initialize Sentry
if settings.SENTRY_DSN:
    sentry_sdk.init(
        dsn=settings.SENTRY_DSN,
        integrations=[FlaskIntegration()],
        traces_sample_rate=1.0
    )

app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY=settings.SECRET_KEY,
    SQLALCHEMY_DATABASE_URI=settings.DATABASE_URL,
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_PORT=587,
    MAIL_USE_TLS=True,
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD")
)

# Initialize extensions
db.init_app(app)
cache = Cache(app, config={'CACHE_TYPE': 'SimpleCache'})
limiter = Limiter(app, key_func=get_remote_address)
CORS(app, origins=settings.ALLOWED_ORIGINS)
mail = Mail(app)

# Stripe setup
if settings.STRIPE_SECRET_KEY:
    stripe.api_key = settings.STRIPE_SECRET_KEY

# OpenAI setup
if settings.OPENAI_API_KEY:
    openai.api_key = settings.OPENAI_API_KEY

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User model for admin
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Admin views
class SecureModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.is_admin

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

admin = Admin(app, name='M6r Admin', template_mode='bootstrap4')
admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Contact, db.session))
admin.add_view(SecureModelView(Newsletter, db.session))
admin.add_view(SecureModelView(Project, db.session))
admin.add_view(SecureModelView(Skill, db.session))
admin.add_view(SecureModelView(Testimonial, db.session))

# API setup
api = Api(app, version='1.0', title='M6r API', description='Portfolio API')

# Routes
@app.route('/')
@cache.cached(timeout=300)
def index():
    # Correct context injection from settings.PORTFOLIO
    portfolio_data = settings.PORTFOLIO.copy()
    
    # Track analytics
    analytics = Analytics(page='/', ip_address=request.remote_addr, user_agent=request.user_agent.string)
    db.session.add(analytics)
    db.session.commit()
    
    return render_template('index.html', portfolio=portfolio_data)

# AI Route...
@app.route('/api/v1/ai/consult', methods=['POST'])
@limiter.limit("10 per hour")
def ai_consult():
    # AI logic...
    return jsonify({"status": "success", "response": "Intelligence engine active."}), 200

# Error handlers...
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500

# Initialize DB
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=settings.PORT, debug=settings.DEBUG)
