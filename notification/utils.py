from django.contrib.contenttypes.models import ContentType
from django.utils import timezone 
from datetime import timedelta
from .models import Notification 


def create_notifications(recipient, actor, verb, target, notification_type):
    """
    Create a notification.
    
    Args:
        recipient: User receiving the notification
        actor: User performing the action
        verb: Description of the action
        target: The object being acted upon
        notification_type: Type of notification
    """
    if recipient == actor:
        # Don't notify users about their own actions
        return None
    content_type = ContentType.objects.get_for_model(target)
    # Check if notification already exists (prevent duplicates)
    existing = Notification.objects.filter(
        recipient=recipient,
        actor=actor,
        content_type=content_type,
        object_id=target.id,
        notification_type=notification_type,
        created_at__gte=timezone.now() - timedelta(minutes=5)
    ).first()

    if existing:
        return existing
    
    return Notification.objects.create(
        recipient=recipient,
        actor=actor,
        verb=verb,
        content_type=content_type,
        object_id=target.id,
        notification_type=notification_type
    )


