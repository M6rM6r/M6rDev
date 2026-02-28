python
from celery import Celery
import os

celery = Celery('m6r_app', broker=os.getenv('REDIS_URL', 'redis://localhost:6379/0'))

celery.conf.update(
    result_backend=os.getenv('REDIS_URL', 'redis://localhost:6379/0'),
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

@celery.task
def send_email_notification(to, subject, body):
    from flask_mail import Message
    from app import mail
    
    with celery.app.app_context():
        msg = Message(subject, recipients=[to])
        msg.body = body
        mail.send(msg)
    return True

@celery.task
def process_payment_webhook(data):
    # Process Stripe webhooks
    import stripe
    stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
    
    # Process webhook data
    print(f"Processing webhook: {data}")
    return True
