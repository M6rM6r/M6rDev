import os
from datetime import datetime

import openai
import sentry_sdk
import stripe
from flask import Flask, abort, flash, jsonify, redirect, render_template, request, url_for
from flask_admin import Admin, AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_caching import Cache
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_login import (
    LoginManager,
    UserMixin,
    current_user,
    login_required,
    login_user,
    logout_user,
)
from flask_mail import Mail, Message
from flask_restx import Api, Resource, fields
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from graphene import ObjectType, Schema, String
from graphene_sqlalchemy import SQLAlchemyObjectType
from pydantic import BaseModel, Field, ValidationError
from sentry_sdk.integrations.flask import FlaskIntegration
from werkzeug.security import check_password_hash, generate_password_hash
from wtforms import BooleanField, PasswordField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length

from core.config import settings
from core.logger import m6r_logger
from models import Analytics, Contact, Newsletter, Project, Skill, Testimonial, db

# Initialize Sentry
if settings.SENTRY_DSN:
    sentry_sdk.init(
        dsn=settings.SENTRY_DSN, integrations=[FlaskIntegration()], traces_sample_rate=1.0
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
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
)

# Initialize extensions
db.init_app(app)
cache = Cache(app, config={"CACHE_TYPE": "SimpleCache"})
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
login_manager.login_view = "login"


# User model for admin
class User(UserMixin, db.Model):
    __tablename__ = "users"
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


# Pydantic Intelligence Models
class AIAssistantRequest(BaseModel):
    query: str = Field(..., min_length=2, max_length=500)
    context: str = Field(default="general")


class AIResponse(BaseModel):
    status: str
    response: str
    tokens_used: int


# Flask-Admin setup
class SecureModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.is_admin

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("login"))


admin = Admin(app, name="M6r Admin", template_mode="bootstrap4")
admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Contact, db.session))
admin.add_view(SecureModelView(Newsletter, db.session))
admin.add_view(SecureModelView(Project, db.session))
admin.add_view(SecureModelView(Skill, db.session))
admin.add_view(SecureModelView(Testimonial, db.session))

# API setup
api = Api(app, version="1.0", title="M6r API", description="Portfolio API")


# Routes
@app.route("/")
@cache.cached(timeout=300)
def index():
    projects = Project.query.filter_by(featured=True).limit(6).all()
    skills = Skill.query.order_by(Skill.order).all()
    stats = {
        "projects": Project.query.count(),
        "clients": Testimonial.query.count(),
        "experience": 5,
        "technologies": Skill.query.count(),
    }

    analytics = Analytics(
        page="/", ip_address=request.remote_addr, user_agent=request.user_agent.string
    )
    db.session.add(analytics)
    db.session.commit()

    return render_template("index.html", projects=projects, skills=skills, stats=stats)


@app.route("/api/v1/ai/consult", methods=["POST"])
@limiter.limit("10 per hour")
def ai_consult():
    try:
        data = AIAssistantRequest(**request.get_json())
        m6r_logger.info(f"AI Query received: {data.query}")

        if not settings.OPENAI_API_KEY:
            return (
                jsonify({"status": "degraded", "response": "AI engine offline (Missing API Key)"}),
                503,
            )

        client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model=settings.AI_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a senior software architect consultant for M6r IT Solutions.",
                },
                {"role": "user", "content": data.query},
            ],
        )

        result = AIResponse(
            status="success",
            response=response.choices[0].message.content,
            tokens_used=response.usage.total_tokens,
        )
        return jsonify(result.model_dump()), 200

    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception as e:
        m6r_logger.error(f"AI Engine Failure: {str(e)}")
        return jsonify({"error": "Internal Intelligence Failure"}), 500


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("admin.index"))
    # Form and login logic...
    return render_template("login.html")


# Initialize DB
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=settings.PORT, debug=settings.DEBUG)
