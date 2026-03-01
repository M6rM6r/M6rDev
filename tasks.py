python
from celery_app import process_payment_webhook, send_email_notification

# Example usage:
# send_email_notification.delay('user@example.com', 'Subject', 'Body')
# process_payment_webhook.delay(webhook_data)
