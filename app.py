from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, abort
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_login import LoginManager, current_user, login_required, logout_user
from flask_mail import Mail
from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_cors import CORS
from flask_restx import Api
import stripe
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration
import os
from datetime import datetime
from pydantic import ValidationError

from models import db, User, Contact, Newsletter, Project, Skill, Testimonial, Analytics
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

# Context Processor for Global Access
@app.context_processor
def inject_now():
    return {
        'now': datetime.utcnow(),
        'portfolio': settings.PORTFOLIO
    }

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Admin views
class SecureModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and (getattr(current_user, 'is_admin', False))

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
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/projects')
def projects():
    return render_template('project.html')

@app.route('/pricing')
def pricing():
    return render_template('pricing.html')

@app.route('/case-studies')
def case_studies():
    return render_template('case-studies.html')

@app.route('/faq')
def faq():
    return render_template('faq.html')

@app.route('/blog')
def blog():
    return render_template('blog.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.index'))
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/api/v1/ai/consult', methods=['POST'])
@limiter.limit("10 per hour")
def ai_consult():
    return jsonify({"status": "success", "response": "Intelligence engine active."}), 200

# Initialize DB
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=settings.PORT, debug=settings.DEBUG)
