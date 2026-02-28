python
from celery_app import send_email_notification, process_payment_webhook

# Example usage:
# send_email_notification.delay('user@example.com', 'Subject', 'Body')
# process_payment_webhook.delay(webhook_data)
