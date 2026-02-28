"""
Database models for M6r Portfolio
"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Contact(db.Model):
    """Contact form submissions"""
    __tablename__ = 'contacts'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)
    timestamp = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )
    read = db.Column(db.Boolean, default=False)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(255))
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'message': self.message,
            'timestamp': self.timestamp.isoformat(),
            'read': self.read
        }
    
    def __repr__(self):
        return f'<Contact {self.email}>'


class Newsletter(db.Model):
    """Newsletter subscriptions"""
    __tablename__ = 'newsletter'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    subscribed_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )
    active = db.Column(db.Boolean, default=True)
    ip_address = db.Column(db.String(45))
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'subscribed_at': self.subscribed_at.isoformat(),
            'active': self.active
        }
    
    def __repr__(self):
        return f'<Newsletter {self.email}>'


class Project(db.Model):
    """Portfolio projects"""
    __tablename__ = 'projects'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50))
    image = db.Column(db.String(500))
    link = db.Column(db.String(500))
    tags = db.Column(db.JSON)
    price = db.Column(db.String(50))
    featured = db.Column(db.Boolean, default=False)
    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )
    views = db.Column(db.Integer, default=0)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'image': self.image,
            'link': self.link,
            'tags': self.tags,
            'price': self.price,
            'featured': self.featured,
            'views': self.views
        }
    
    def __repr__(self):
        return f'<Project {self.title}>'


class Skill(db.Model):
    """Skills and proficiency levels"""
    __tablename__ = 'skills'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    level = db.Column(db.Integer, nullable=False)  # 0-100
    category = db.Column(db.String(50), nullable=False)
    icon = db.Column(db.String(10))
    order = db.Column(db.Integer, default=0)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'level': self.level,
            'category': self.category,
            'icon': self.icon
        }
    
    def __repr__(self):
        return f'<Skill {self.name}>'


class Testimonial(db.Model):
    """Client testimonials"""
    __tablename__ = 'testimonials'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(100))
    company = db.Column(db.String(100))
    text = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, default=5)  # 1-5
    image = db.Column(db.String(500))
    featured = db.Column(db.Boolean, default=False)
    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'role': self.role,
            'company': self.company,
            'text': self.text,
            'rating': self.rating,
            'image': self.image
        }
    
    def __repr__(self):
        return f'<Testimonial {self.name}>'


class Analytics(db.Model):
    """Page view analytics"""
    __tablename__ = 'analytics'
    
    id = db.Column(db.Integer, primary_key=True)
    page = db.Column(db.String(200), nullable=False)
    timestamp = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(255))
    referrer = db.Column(db.String(500))
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'page': self.page,
            'timestamp': self.timestamp.isoformat()
        }
    
    def __repr__(self):
        return f'<Analytics {self.page}>'


def init_db(app):
    """Initialize database"""
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
        print("Database initialized successfully!")


def seed_database(app):
    """Seed database with initial data"""
    with app.app_context():
        # Check if data already exists
        if Skill.query.first():
            print("Database already seeded")
            return
        
        # Add skills
        skills = [
            Skill(name='Python', level=95, category='Backend'),
            Skill(name='Flask', level=90, category='Backend'),
            Skill(name='JavaScript', level=88, category='Frontend'),
            Skill(name='React', level=85, category='Frontend'),
            Skill(name='HTML/CSS', level=92, category='Frontend'),
            Skill(name='SQL', level=87, category='Database'),
            Skill(name='AI/ML', level=80, category='AI'),
            Skill(name='APIs', level=89, category='Backend'),
            Skill(name='Docker', level=75, category='DevOps'),
            Skill(name='Git', level=93, category='Tools'),
            Skill(name='Flutter', level=82, category='Mobile'),
            Skill(name='Figma Design', level=80, category='Design'),
            Skill(name='Node.js', level=86, category='Backend'),
            Skill(name='AWS', level=78, category='Cloud'),
            Skill(name='MongoDB', level=82, category='Database'),
            Skill(name='GraphQL', level=76, category='Backend')
        ]
        db.session.bulk_save_objects(skills)
        
        # Add testimonials
        testimonials = [
            Testimonial(
                name='Ahmed Hassan',
                role='CEO',
                company='Tech Innovations',
                text='Outstanding work!',
                rating=5,
                image='👨‍💼'
            ),
            Testimonial(
                name='Fatima Mohammed',
                role='Product Manager',
                text='Professional and reliable.',
                rating=5,
                image='👩‍💼'
            ),
            Testimonial(
                name='Hassan Ibrahim',
                role='Founder',
                text='Best developer!',
                rating=5,
                image='👨‍💻'
            )
        ]
        db.session.bulk_save_objects(testimonials)
        
        db.session.commit()
        print("Database seeded successfully!")
# ... existing code ...
from flask_login import UserMixin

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

    def __repr__(self):
        return f'<User {self.username}>'
# ... existing code ...