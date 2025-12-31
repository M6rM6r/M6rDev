"""
Email notification system for M6r Portfolio
"""
from flask_mail import Mail, Message
from flask import render_template_string
import logging

logger = logging.getLogger(__name__)

mail = Mail()


def init_mail(app):
    """Initialize Flask-Mail"""
    mail.init_app(app)


# Email templates
CONTACT_NOTIFICATION_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: #00ff41; color: #000; padding: 20px; text-align: center; }
        .content { background: #f4f4f4; padding: 20px; margin-top: 20px; }
        .field { margin-bottom: 15px; }
        .label { font-weight: bold; color: #555; }
        .value { margin-top: 5px; }
        .footer { text-align: center; margin-top: 20px; font-size: 12px; color: #777; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>New Contact Form Submission</h1>
        </div>
        <div class="content">
            <div class="field">
                <div class="label">Name:</div>
                <div class="value">{{ name }}</div>
            </div>
            <div class="field">
                <div class="label">Email:</div>
                <div class="value">{{ email }}</div>
            </div>
            <div class="field">
                <div class="label">Message:</div>
                <div class="value">{{ message }}</div>
            </div>
            <div class="field">
                <div class="label">Submitted:</div>
                <div class="value">{{ timestamp }}</div>
            </div>
        </div>
        <div class="footer">
            <p>This is an automated notification from m6r.site</p>
        </div>
    </div>
</body>
</html>
"""

CONTACT_CONFIRMATION_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: #00ff41; color: #000; padding: 20px; text-align: center; }
        .content { padding: 20px; margin-top: 20px; }
        .footer { text-align: center; margin-top: 20px; font-size: 12px; color: #777; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Thank You for Contacting M6r</h1>
        </div>
        <div class="content">
            <p>Hi {{ name }},</p>
            <p>Thank you for reaching out to us. We have received your message and will get back to you as soon as possible.</p>
            <p><strong>Your message:</strong></p>
            <p style="background: #f4f4f4; padding: 15px; border-left: 4px solid #00ff41;">
                {{ message }}
            </p>
            <p>We typically respond within 24-48 hours.</p>
            <p>Best regards,<br>The M6r Team</p>
        </div>
        <div class="footer">
            <p>M6r - Software Production</p>
            <p>contact@m6r.site | https://m6r.site</p>
        </div>
    </div>
</body>
</html>
"""

NEWSLETTER_WELCOME_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: #00ff41; color: #000; padding: 20px; text-align: center; }
        .content { padding: 20px; margin-top: 20px; }
        .footer { text-align: center; margin-top: 20px; font-size: 12px; color: #777; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Welcome to M6r Newsletter!</h1>
        </div>
        <div class="content">
            <p>Thank you for subscribing to our newsletter!</p>
            <p>You'll receive updates about:</p>
            <ul>
                <li>New projects and case studies</li>
                <li>Tech insights and tutorials</li>
                <li>Special offers and announcements</li>
                <li>Industry trends and best practices</li>
            </ul>
            <p>Stay tuned for exciting content!</p>
            <p>Best regards,<br>The M6r Team</p>
        </div>
        <div class="footer">
            <p>M6r - Software Production</p>
            <p>contact@m6r.site | https://m6r.site</p>
        </div>
    </div>
</body>
</html>
"""


def send_contact_notification(name, email, message, timestamp):
    """
    Send notification email to admin about new contact
    """
    try:
        html_body = render_template_string(
            CONTACT_NOTIFICATION_TEMPLATE,
            name=name,
            email=email,
            message=message,
            timestamp=timestamp
        )
        
        msg = Message(
            subject=f'New Contact Form Submission from {name}',
            recipients=[mail.app.config.get('ADMIN_EMAIL')],
            html=html_body
        )
        
        mail.send(msg)
        logger.info(f"Contact notification sent for {email}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to send contact notification: {str(e)}")
        return False


def send_contact_confirmation(name, email, message):
    """
    Send confirmation email to user who submitted contact form
    """
    try:
        html_body = render_template_string(
            CONTACT_CONFIRMATION_TEMPLATE,
            name=name,
            message=message
        )
        
        msg = Message(
            subject='Thank you for contacting M6r',
            recipients=[email],
            html=html_body
        )
        
        mail.send(msg)
        logger.info(f"Contact confirmation sent to {email}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to send contact confirmation: {str(e)}")
        return False


def send_newsletter_welcome(email):
    """
    Send welcome email to new newsletter subscriber
    """
    try:
        html_body = render_template_string(NEWSLETTER_WELCOME_TEMPLATE)
        
        msg = Message(
            subject='Welcome to M6r Newsletter!',
            recipients=[email],
            html=html_body
        )
        
        mail.send(msg)
        logger.info(f"Newsletter welcome sent to {email}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to send newsletter welcome: {str(e)}")
        return False


def send_bulk_newsletter(subject, content, subscribers):
    """
    Send newsletter to multiple subscribers
    """
    success_count = 0
    failed_count = 0
    
    for subscriber in subscribers:
        try:
            msg = Message(
                subject=subject,
                recipients=[subscriber],
                html=content
            )
            
            mail.send(msg)
            success_count += 1
            
        except Exception as e:
            logger.error(
                f"Failed to send newsletter to {subscriber}: {str(e)}"
            )
            failed_count += 1
    
    logger.info(
        f"Newsletter sent: {success_count} success, {failed_count} failed"
    )
    
    return success_count, failed_count
