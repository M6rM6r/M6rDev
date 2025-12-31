"""
Webhook system for M6r Portfolio
Send notifications to external services
"""
import requests
import json
import logging
from datetime import datetime
from functools import wraps
import hashlib
import hmac

logger = logging.getLogger(__name__)


class WebhookManager:
    """Manage webhook subscriptions and deliveries"""
    
    def __init__(self):
        self.webhooks = {}
        self.delivery_history = []
    
    def register(self, name, url, events, secret=None):
        """
        Register a webhook
        
        Args:
            name: Webhook name
            url: Webhook URL
            events: List of events to subscribe to
            secret: Secret for HMAC signature
        """
        self.webhooks[name] = {
            'url': url,
            'events': events,
            'secret': secret,
            'active': True,
            'created_at': datetime.utcnow(),
            'deliveries': 0,
            'failures': 0
        }
        
        logger.info(f"Registered webhook: {name} -> {url}")
    
    def unregister(self, name):
        """Unregister webhook"""
        if name in self.webhooks:
            del self.webhooks[name]
            logger.info(f"Unregistered webhook: {name}")
            return True
        return False
    
    def send(self, event, data):
        """
        Send webhook notification
        
        Args:
            event: Event name (contact_created, newsletter_subscribed, etc.)
            data: Event data dictionary
        """
        results = []
        
        for name, webhook in self.webhooks.items():
            if not webhook['active']:
                continue
            
            if event not in webhook['events']:
                continue
            
            result = self._deliver(name, webhook, event, data)
            results.append(result)
        
        return results
    
    def _deliver(self, name, webhook, event, data):
        """Deliver webhook to endpoint"""
        payload = {
            'event': event,
            'data': data,
            'timestamp': datetime.utcnow().isoformat(),
            'webhook': name
        }
        
        headers = {
            'Content-Type': 'application/json',
            'User-Agent': 'M6r-Portfolio-Webhook/1.0'
        }
        
        # Add signature if secret is provided
        if webhook.get('secret'):
            signature = self._generate_signature(
                json.dumps(payload),
                webhook['secret']
            )
            headers['X-Webhook-Signature'] = signature
        
        try:
            response = requests.post(
                webhook['url'],
                json=payload,
                headers=headers,
                timeout=10
            )
            
            success = response.status_code < 400
            
            if success:
                webhook['deliveries'] += 1
                logger.info(
                    f"Webhook delivered: {name} ({event}) -> {response.status_code}"
                )
            else:
                webhook['failures'] += 1
                logger.warning(
                    f"Webhook failed: {name} ({event}) -> {response.status_code}"
                )
            
            delivery = {
                'webhook': name,
                'event': event,
                'timestamp': datetime.utcnow(),
                'success': success,
                'status_code': response.status_code,
                'response': response.text[:200]
            }
            
            self.delivery_history.append(delivery)
            
            return delivery
            
        except Exception as e:
            webhook['failures'] += 1
            logger.error(f"Webhook error: {name} ({event}) -> {str(e)}")
            
            delivery = {
                'webhook': name,
                'event': event,
                'timestamp': datetime.utcnow(),
                'success': False,
                'error': str(e)
            }
            
            self.delivery_history.append(delivery)
            return delivery
    
    def _generate_signature(self, payload, secret):
        """Generate HMAC signature for webhook"""
        return hmac.new(
            secret.encode(),
            payload.encode(),
            hashlib.sha256
        ).hexdigest()
    
    def verify_signature(self, payload, signature, secret):
        """Verify webhook signature"""
        expected = self._generate_signature(payload, secret)
        return hmac.compare_digest(expected, signature)
    
    def get_stats(self, name=None):
        """Get webhook statistics"""
        if name:
            webhook = self.webhooks.get(name)
            if webhook:
                return {
                    'name': name,
                    'deliveries': webhook['deliveries'],
                    'failures': webhook['failures'],
                    'success_rate': (
                        webhook['deliveries'] /
                        (webhook['deliveries'] + webhook['failures']) * 100
                        if (webhook['deliveries'] + webhook['failures']) > 0
                        else 0
                    )
                }
        
        return {
            'total_webhooks': len(self.webhooks),
            'active_webhooks': sum(
                1 for w in self.webhooks.values() if w['active']
            ),
            'total_deliveries': sum(
                w['deliveries'] for w in self.webhooks.values()
            ),
            'total_failures': sum(
                w['failures'] for w in self.webhooks.values()
            )
        }
    
    def get_history(self, limit=100):
        """Get delivery history"""
        return self.delivery_history[-limit:]


webhook_manager = WebhookManager()


# Decorator to trigger webhooks
def webhook_trigger(event):
    """
    Decorator to trigger webhooks on function completion
    
    Usage:
        @webhook_trigger('contact_created')
        def create_contact(data):
            # Create contact
            return contact
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            result = f(*args, **kwargs)
            
            # Trigger webhook with result data
            if result:
                webhook_manager.send(event, result)
            
            return result
        
        return decorated_function
    return decorator


# Pre-configured webhook events
WEBHOOK_EVENTS = {
    'contact_created': 'New contact form submission',
    'newsletter_subscribed': 'New newsletter subscription',
    'project_viewed': 'Project page viewed',
    'api_error': 'API error occurred',
    'admin_action': 'Admin performed action',
    'data_export': 'Data export completed',
    'user_login': 'User logged in',
    'user_logout': 'User logged out',
}


# Webhook receivers (for incoming webhooks)
class WebhookReceiver:
    """Receive and process incoming webhooks"""
    
    def __init__(self):
        self.handlers = {}
    
    def register_handler(self, event, handler):
        """
        Register handler for webhook event
        
        Args:
            event: Event type
            handler: Function to handle event
        """
        self.handlers[event] = handler
    
    def process(self, event, data, signature=None, secret=None):
        """
        Process incoming webhook
        
        Args:
            event: Event type
            data: Event data
            signature: Webhook signature (optional)
            secret: Shared secret for verification (optional)
        
        Returns:
            Processing result
        """
        # Verify signature if provided
        if signature and secret:
            payload = json.dumps(data)
            if not webhook_manager.verify_signature(payload, signature, secret):
                logger.warning("Invalid webhook signature")
                return {'error': 'Invalid signature'}
        
        # Find handler
        handler = self.handlers.get(event)
        
        if not handler:
            logger.warning(f"No handler for webhook event: {event}")
            return {'error': 'Unknown event'}
        
        try:
            result = handler(data)
            logger.info(f"Webhook processed: {event}")
            return {'success': True, 'result': result}
        except Exception as e:
            logger.error(f"Webhook processing error: {str(e)}")
            return {'error': str(e)}


webhook_receiver = WebhookReceiver()


# Built-in webhook integrations
class SlackWebhook:
    """Send notifications to Slack"""
    
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url
    
    def send(self, text, channel=None, username='M6r Bot'):
        """Send message to Slack"""
        payload = {
            'text': text,
            'username': username
        }
        
        if channel:
            payload['channel'] = channel
        
        try:
            response = requests.post(
                self.webhook_url,
                json=payload,
                timeout=10
            )
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Slack webhook error: {str(e)}")
            return False


class DiscordWebhook:
    """Send notifications to Discord"""
    
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url
    
    def send(self, content, username='M6r Bot', embeds=None):
        """Send message to Discord"""
        payload = {
            'content': content,
            'username': username
        }
        
        if embeds:
            payload['embeds'] = embeds
        
        try:
            response = requests.post(
                self.webhook_url,
                json=payload,
                timeout=10
            )
            return response.status_code == 204
        except Exception as e:
            logger.error(f"Discord webhook error: {str(e)}")
            return False


class EmailWebhook:
    """Send webhooks via email"""
    
    def __init__(self, recipient):
        self.recipient = recipient
    
    def send(self, subject, body):
        """Send webhook notification via email"""
        from email_service import mail
        from flask_mail import Message
        
        try:
            msg = Message(
                subject=f"[Webhook] {subject}",
                recipients=[self.recipient],
                body=body
            )
            mail.send(msg)
            return True
        except Exception as e:
            logger.error(f"Email webhook error: {str(e)}")
            return False
