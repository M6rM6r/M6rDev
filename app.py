# ... existing code ...
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, g, session, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_admin import Admin, AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, SelectField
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
from functools import wraps
from models import db, Contact, Newsletter, Project, Skill, Testimonial, Analytics
from config import config

# Initialize Sentry
sentry_sdk.init(
    dsn=os.getenv('SENTRY_DSN'),
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0
)

app = Flask(__name__)
app.config.from_object(config['development'])  # Change to 'production' for prod

# Initialize extensions
db.init_app(app)
cache = Cache(app)
limiter = Limiter(app, key_func=get_remote_address)
CORS(app)
mail = Mail(app)

# Stripe setup
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Flask-Admin setup
admin = Admin(app, name='M6r Admin', template_mode='bootstrap4')

# API setup
api = Api(app, version='1.0', title='M6r API', description='Portfolio API')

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
        from werkzeug.security import generate_password_hash
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        from werkzeug.security import check_password_hash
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

admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(Contact, db.session))
admin.add_view(SecureModelView(Newsletter, db.session))
admin.add_view(SecureModelView(Project, db.session))
admin.add_view(SecureModelView(Skill, db.session))
admin.add_view(SecureModelView(Testimonial, db.session))

# Forms
class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    message = TextAreaField('Message', validators=[DataRequired(), Length(min=10, max=5000)])
    submit = SubmitField('Send Message')

# API models
contact_model = api.model('Contact', {
    'name': fields.String(required=True),
    'email': fields.String(required=True),
    'message': fields.String(required=True)
})

# Routes
@app.route('/')
@cache.cached(timeout=300)
def index():
    projects = Project.query.filter_by(featured=True).limit(6).all()
    testimonials = Testimonial.query.filter_by(featured=True).limit(3).all()
    skills = Skill.query.order_by(Skill.order).all()
    stats = {
        'projects': Project.query.count(),
        'clients': Testimonial.query.count(),
        'experience': 5,  # years
        'technologies': Skill.query.count()
    }
    
    # Track analytics
    analytics = Analytics(page='/', ip_address=request.remote_addr, user_agent=request.user_agent.string)
    db.session.add(analytics)
    db.session.commit()
    
    return render_template('index.html', projects=projects, testimonials=testimonials, skills=skills, stats=stats)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            return redirect(url_for('admin.index'))
        flash('Invalid username or password')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/contact', methods=['GET', 'POST'])
@limiter.limit("5 per minute")
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        contact = Contact(
            name=form.name.data,
            email=form.email.data,
            message=form.message.data,
            ip_address=request.remote_addr,
            user_agent=request.user_agent.string
        )
        db.session.add(contact)
        db.session.commit()
        
        # Send email notification
        msg = Message('New Contact Form Submission', recipients=[app.config['ADMIN_EMAIL']])
        msg.body = f"Name: {form.name.data}\nEmail: {form.email.data}\nMessage: {form.message.data}"
        mail.send(msg)
        
        flash('Message sent successfully!')
        return redirect(url_for('contact'))
    return render_template('contact.html', form=form)

# API routes
@api.route('/contacts')
class ContactList(Resource):
    @api.expect(contact_model)
    def post(self):
        data = request.get_json()
        contact = Contact(
            name=data['name'],
            email=data['email'],
            message=data['message'],
            ip_address=request.remote_addr,
            user_agent=request.user_agent.string
        )
        db.session.add(contact)
        db.session.commit()
        return {'message': 'Contact submitted successfully'}, 201

@api.route('/projects')
class ProjectList(Resource):
    def get(self):
        projects = Project.query.all()
        return [p.to_dict() for p in projects]

@api.route('/skills')
class SkillList(Resource):
    def get(self):
        skills = Skill.query.all()
        return [s.to_dict() for s in skills]

@api.route('/testimonials')
class TestimonialList(Resource):
    def get(self):
        testimonials = Testimonial.query.all()
        return [t.to_dict() for t in testimonials]

@api.route('/stats')
class Stats(Resource):
    def get(self):
        return {
            'projects': Project.query.count(),
            'clients': Testimonial.query.count(),
            'experience': 5,
            'technologies': Skill.query.count()
        }

# Payment routes
@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    data = request.get_json()
    price_id = data.get('price_id')
    
    try:
        checkout_session = stripe.checkout.Session.create(
            line_items=[{
                'price': price_id,
                'quantity': 1,
            }],
            mode='payment',
            success_url=url_for('payment_success', _external=True),
            cancel_url=url_for('payment_cancel', _external=True),
        )
        return jsonify({'url': checkout_session.url})
    except Exception as e:
        return jsonify(error=str(e)), 403

@app.route('/payment-success')
def payment_success():
    return render_template('payment_success.html')

@app.route('/payment-cancel')
def payment_cancel():
    return render_template('payment_cancel.html')

# GraphQL
class Query(ObjectType):
    hello = String()
    
    def resolve_hello(self, info):
        return 'Hello from GraphQL!'

schema = Schema(query=Query)

@app.route('/graphql', methods=['GET', 'POST'])
def graphql():
    if request.method == 'GET':
        return render_template('graphql.html')
    data = request.get_json()
    result = schema.execute(data['query'])
    return jsonify(result.data)

# Admin index view
class MyAdminIndexView(AdminIndexView):
    @expose('/')
    @login_required
    def index(self):
        if not current_user.is_admin:
            abort(403)
        return super().index()

admin.index_view = MyAdminIndexView()

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500

# CLI commands
@app.cli.command('create-admin')
def create_admin():
    username = input('Username: ')
    email = input('Email: ')
    password = input('Password: ')
    
    user = User(username=username, email=email, is_admin=True)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    print('Admin user created')

@app.cli.command('seed-db')
def seed_db():
    from models import seed_database
    seed_database(app)

# Initialize DB
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
# ... existing code ...
