"""
M6r Portfolio - Flask Backend Application
A professional portfolio website with RESTful APIs
"""
from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json
import os
import logging
from functools import wraps

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Portfolio data
PORTFOLIO = {
    'name': 'Matar al Matar',
    'title': 'Software Producer',
    'bio': 'Building digital experiences with cutting-edge technology',
    'email': 'www@m6r.site',
    'phone': '+966 559 707 955',
    'website': 'www.m6r.site',
    'location': 'Saudi Arabia',
    'social': {
        'github': 'https://github.com',
        'linkedin': 'https://linkedin.com',
        'twitter': 'https://twitter.com',
        'whatsapp': 'https://wa.me/966559707955'
    },
    'stats': {
        'projects_completed': 15,
        'clients_served': 8,
        'years_experience': 3,
        'tech_stack_count': 12,
        'uptime': '99.9%',
        'satisfaction_rate': '98%'
    },
    'skills': [
        {'name': 'Python', 'level': 95, 'category': 'Backend'},
        {'name': 'Flask', 'level': 90, 'category': 'Backend'},
        {'name': 'JavaScript', 'level': 88, 'category': 'Frontend'},
        {'name': 'React', 'level': 85, 'category': 'Frontend'},
        {'name': 'HTML/CSS', 'level': 92, 'category': 'Frontend'},
        {'name': 'SQL', 'level': 87, 'category': 'Database'},
        {'name': 'AI/ML', 'level': 80, 'category': 'AI'},
        {'name': 'APIs', 'level': 89, 'category': 'Backend'},
        {'name': 'Docker', 'level': 75, 'category': 'DevOps'},
        {'name': 'Git', 'level': 93, 'category': 'Tools'},
        {'name': 'Flutter', 'level': 82, 'category': 'Mobile'},
        {'name': 'Figma Design', 'level': 80, 'category': 'Design'},
        {'name': 'Node.js', 'level': 86, 'category': 'Backend'},
        {'name': 'AWS', 'level': 78, 'category': 'Cloud'},
        {'name': 'MongoDB', 'level': 82, 'category': 'Database'},
        {'name': 'GraphQL', 'level': 76, 'category': 'Backend'}
    ],
    'testimonials': [
        {
            'id': 1,
            'name': 'Ahmed Hassan',
            'role': 'CEO, Tech Innovations',
            'text': 'Outstanding work!',
            'rating': 5,
            'image': '👨‍💼'
        },
        {
            'id': 2,
            'name': 'Fatima Mohammed',
            'role': 'Product Manager',
            'text': 'Professional and reliable.',
            'rating': 5,
            'image': '👩‍💼'
        },
        {
            'id': 3,
            'name': 'Hassan Ibrahim',
            'role': 'Founder',
            'text': 'Best developer!',
            'rating': 5,
            'image': '👨‍💻'
        }
    ],
    'case_studies': [
        {
            'id': 1,
            'title': 'E-Commerce Redesign',
            'challenge': 'Legacy system',
            'solution': 'Built React/Flask',
            'result': '300% performance',
            'technologies': ['React', 'Flask', 'PostgreSQL'],
            'duration': '3 months'
        },
        {
            'id': 2,
            'title': 'AI Dashboard',
            'challenge': 'Real-time data',
            'solution': 'ML models',
            'result': '40 hours saved/week',
            'technologies': ['Python', 'TensorFlow'],
            'duration': '2 months'
        }
    ],
    'faq': [
        {
            'id': 1,
            'question': 'What is your typical project timeline?',
            'answer': 'Simple: 1-2 weeks. Medium: 1-3 months. '
                     'Complex: 3-6 months.'
        },
        {
            'id': 2,
            'question': 'Do you provide post-launch support?',
            'answer': 'Yes, 30 days free. Extended packages available.'
        },
        {
            'id': 3,
            'question': 'What technologies do you specialize in?',
            'answer': 'Python, JavaScript, React, Flutter, AI/ML, Docker.'
        },
        {
            'id': 4,
            'question': 'Can you handle large-scale projects?',
            'answer': 'Yes, enterprise-level applications.'
        },
        {
            'id': 5,
            'question': 'What\'s your process?',
            'answer': 'Discovery → Planning → Development → Testing → '
                     'Deployment → Support'
        },
        {
            'id': 6,
            'question': 'Do you offer maintenance?',
            'answer': 'Yes, flexible maintenance packages available.'
        }
    ],
    'pricing_plans': [
        {
            'id': 1,
            'name': 'Starter',
            'price': 1500,
            'currency': 'SAR',
            'duration': 'per project',
            'features': ['Basic website', '5 pages', 'Responsive'],
            'best_for': 'Small businesses'
        },
        {
            'id': 2,
            'name': 'Professional',
            'price': 5000,
            'currency': 'SAR',
            'duration': 'per project',
            'features': ['Custom website', 'APIs', 'Analytics'],
            'best_for': 'Growing companies',
            'popular': True
        },
        {
            'id': 3,
            'name': 'Enterprise',
            'price': 'Custom',
            'currency': 'SAR',
            'duration': 'negotiable',
            'features': ['24/7 Support', 'Dedicated team', 'Custom'],
            'best_for': 'Corporations'
        }
    ],
    'products': [
        {
            'id': 1,
            'title': 'wassistant.site',
            'description': 'WhatsApp AI Assistant Platform - Intelligent automation for seamless communication',
            'category': 'Web App',
            'image': 'https://wassistant.site/static/cover.png',
            'link': 'https://wassistant.site/',
            'tags': ['Python', 'Flask', 'AI', 'WhatsApp']
        },
        {
            'id': 2,
            'title': 'E-Commerce Solution',
            'description': 'Full-stack platform',
            'category': 'Web App',
            'image': 'https://via.placeholder.com/400x300',
            'link': '#',
            'tags': ['React', 'Node.js']
        },
        {
            'id': 3,
            'title': 'AI Analytics Dashboard',
            'description': 'Real-time analytics',
            'category': 'Dashboard',
            'image': 'https://via.placeholder.com/400x300',
            'link': '#',
            'tags': ['Python', 'TensorFlow']
        },
        {
            'id': 4,
            'title': 'Mobile Fitness Tracker',
            'description': 'Fitness tracking app',
            'category': 'Mobile App',
            'image': 'https://via.placeholder.com/400x300',
            'link': '#',
            'tags': ['Flutter']
        },
        {
            'id': 5,
            'title': 'Portfolio Development',
            'description': 'Portfolio service',
            'category': 'Service',
            'image': 'https://via.placeholder.com/400x300',
            'link': '#',
            'tags': ['Web Design'],
            'price': '707 SAR'
        }
    ],
    'services': [
        {
            'icon': '⚡',
            'title': 'Web Development',
            'description': 'Modern web applications',
            'features': ['React', 'Flask']
        },
        {
            'icon': '🤖',
            'title': 'AI Integration',
            'description': 'ML solutions',
            'features': ['ML Models', 'NLP']
        },
        {
            'icon': '📱',
            'title': 'Mobile Apps',
            'description': 'Cross-platform apps',
            'features': ['iOS', 'Android']
        },
        {
            'icon': '🔧',
            'title': 'Custom Tools',
            'description': 'Tailored solutions',
            'features': ['APIs', 'Automation']
        },
        {
            'icon': '🎨',
            'title': 'UI/UX Design',
            'description': 'Modern interface design',
            'features': ['Figma', 'Prototyping']
        },
        {
            'icon': '☁️',
            'title': 'Cloud & DevOps',
            'description': 'Deployment management',
            'features': ['Docker', 'CI/CD']
        }
    ]
}


# Error handling decorator
def handle_errors(f):
    """Decorator for handling errors in routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {f.__name__}: {str(e)}")
            return jsonify({'error': 'Internal server error'}), 500
    return decorated_function


# Input validation helper
def validate_contact_input(data):
    """Validate contact form input"""
    required_fields = ['name', 'email', 'message']
    
    for field in required_fields:
        if not data.get(field):
            return False, f"Missing required field: {field}"
    
    # Basic email validation
    email = data.get('email', '')
    if '@' not in email or '.' not in email:
        return False, "Invalid email format"
    
    # Length validation
    if len(data.get('name', '')) < 2:
        return False, "Name must be at least 2 characters"
    
    if len(data.get('message', '')) < 10:
        return False, "Message must be at least 10 characters"
    
    return True, "Valid"


# File persistence helpers
def append_to_json_file(filename, data):
    """Append data to JSON file"""
    try:
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False) + '\n')
        return True
    except Exception as e:
        logger.error(f"Error writing to {filename}: {str(e)}")
        return False


def read_json_file(filename):
    """Read JSON file line by line"""
    data = []
    if os.path.exists(filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        data.append(json.loads(line))
        except Exception as e:
            logger.error(f"Error reading {filename}: {str(e)}")
    return data


# Routes
@app.route('/')
@handle_errors
def index():
    """Homepage route"""
    return render_template('index.html', portfolio=PORTFOLIO)


@app.route('/about')
@handle_errors
def about():
    """About page route"""
    return render_template('about.html', portfolio=PORTFOLIO)


@app.route('/services')
@handle_errors
def services():
    """Services page route"""
    return render_template('services.html', portfolio=PORTFOLIO)


@app.route('/pricing')
@handle_errors
def pricing():
    """Pricing page route"""
    return render_template('pricing.html', portfolio=PORTFOLIO)


@app.route('/case-studies')
@handle_errors
def case_studies():
    """Case studies page route"""
    return render_template('case-studies.html', portfolio=PORTFOLIO)


@app.route('/faq')
@handle_errors
def faq():
    """FAQ page route"""
    return render_template('faq.html', portfolio=PORTFOLIO)


@app.route('/blog')
@handle_errors
def blog():
    """Blog page route"""
    return render_template('blog.html', portfolio=PORTFOLIO)


@app.route('/contact')
@handle_errors
def contact_page():
    """Contact page route"""
    return render_template('contact.html', portfolio=PORTFOLIO)


@app.route('/project/<int:project_id>')
@handle_errors
def project_detail(project_id):
    """Project detail page route"""
    project = next(
        (p for p in PORTFOLIO['products'] if p['id'] == project_id),
        None
    )
    if project:
        return render_template(
            'project.html',
            project=project,
            portfolio=PORTFOLIO
        )
    return jsonify({'error': 'Project not found'}), 404


# API Endpoints
@app.route('/api/contact', methods=['POST'])
@handle_errors
def contact_api():
    """Handle contact form submissions"""
    data = request.json
    
    # Validate input
    is_valid, message = validate_contact_input(data)
    if not is_valid:
        return jsonify({'success': False, 'message': message}), 400
    
    # Prepare log entry
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'name': data.get('name'),
        'email': data.get('email'),
        'message': data.get('message')
    }
    
    # Save to file
    if append_to_json_file('contacts.json', log_entry):
        logger.info(f"New contact from {data.get('email')}")
        return jsonify({
            'success': True,
            'message': 'Thank you for contacting us!'
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Error saving contact'
        }), 500


@app.route('/api/projects')
@handle_errors
def get_projects():
    """Get all projects"""
    return jsonify(PORTFOLIO['products'])


@app.route('/api/skills')
@handle_errors
def get_skills():
    """Get all skills"""
    return jsonify(PORTFOLIO['skills'])


@app.route('/api/stats')
@handle_errors
def get_stats():
    """Get portfolio statistics"""
    return jsonify(PORTFOLIO['stats'])


@app.route('/api/testimonials')
@handle_errors
def get_testimonials():
    """Get testimonials"""
    return jsonify(PORTFOLIO['testimonials'])


@app.route('/api/case-studies')
@handle_errors
def get_case_studies():
    """Get case studies"""
    return jsonify(PORTFOLIO['case_studies'])


@app.route('/api/faq')
@handle_errors
def get_faq():
    """Get FAQ items"""
    return jsonify(PORTFOLIO['faq'])


@app.route('/api/pricing')
@handle_errors
def get_pricing():
    """Get pricing plans"""
    return jsonify(PORTFOLIO['pricing_plans'])


@app.route('/api/services')
@handle_errors
def get_services():
    """Get all services"""
    return jsonify(PORTFOLIO['services'])


@app.route('/api/newsletter', methods=['POST'])
@handle_errors
def newsletter():
    """Handle newsletter subscriptions"""
    data = request.json
    email = data.get('email')
    
    if not email:
        return jsonify({
            'success': False,
            'message': 'Email required'
        }), 400
    
    # Basic email validation
    if '@' not in email or '.' not in email:
        return jsonify({
            'success': False,
            'message': 'Invalid email format'
        }), 400
    
    newsletter_entry = {
        'timestamp': datetime.now().isoformat(),
        'email': email
    }
    
    if append_to_json_file('newsletter.json', newsletter_entry):
        logger.info(f"New newsletter subscription: {email}")
        return jsonify({
            'success': True,
            'message': 'Successfully subscribed!'
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Error processing subscription'
        }), 500


@app.route('/admin')
@handle_errors
def admin_dashboard():
    """Admin dashboard with statistics"""
    contacts = read_json_file('contacts.json')
    newsletter = read_json_file('newsletter.json')
    
    avg_rating = 0
    if PORTFOLIO['testimonials']:
        total_rating = sum(
            t.get('rating', 5) for t in PORTFOLIO['testimonials']
        )
        avg_rating = total_rating / len(PORTFOLIO['testimonials'])
    
    stats = {
        'total_contacts': len(contacts),
        'total_newsletter': len(newsletter),
        'total_projects': len(PORTFOLIO['products']),
        'total_services': len(PORTFOLIO['services']),
        'avg_rating': avg_rating
    }
    
    return jsonify({
        'status': 'success',
        'stats': stats,
        'recent_contacts': contacts[-5:],
        'recent_newsletter': newsletter[-5:]
    })


@app.route('/api/admin/export')
@handle_errors
def export_data():
    """Export all data for backup"""
    contacts = read_json_file('contacts.json')
    newsletter = read_json_file('newsletter.json')
    
    return jsonify({
        'timestamp': datetime.now().isoformat(),
        'contacts': contacts,
        'newsletter_subscribers': newsletter
    })


@app.route('/api/skills/category/<category>')
@handle_errors
def get_skills_by_category(category):
    """Get skills filtered by category"""
    filtered = [
        s for s in PORTFOLIO['skills'] if s['category'] == category
    ]
    categories = list(set(s['category'] for s in PORTFOLIO['skills']))
    
    return jsonify({
        'category': category,
        'skills': filtered,
        'available_categories': categories
    })


@app.route('/api/categories')
@handle_errors
def get_categories():
    """Get all skill categories with counts"""
    categories = list(set(s['category'] for s in PORTFOLIO['skills']))
    skills_per_category = {
        cat: len([
            s for s in PORTFOLIO['skills'] if s['category'] == cat
        ])
        for cat in categories
    }
    
    return jsonify({
        'categories': categories,
        'skills_per_category': skills_per_category
    })


@app.route('/api/stats/summary')
@handle_errors
def stats_summary():
    """Get comprehensive statistics summary"""
    return jsonify({
        'stats': PORTFOLIO['stats'],
        'skills_count': len(PORTFOLIO['skills']),
        'projects_count': len(PORTFOLIO['products']),
        'services_count': len(PORTFOLIO['services']),
        'testimonials_count': len(PORTFOLIO['testimonials']),
        'case_studies_count': len(PORTFOLIO['case_studies']),
        'faq_count': len(PORTFOLIO['faq']),
        'pricing_tiers': len(PORTFOLIO['pricing_plans'])
    })


@app.route('/api/health')
@handle_errors
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    logger.warning(f"404 error: {request.url}")
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"500 error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Use PORT environment variable for Cloud Run compatibility
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting Flask app on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
