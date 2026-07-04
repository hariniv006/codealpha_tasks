
from .models import Notification

def notification_count(request):
    """Add notification count to all templates"""
    try:
        if request.user.is_authenticated:
            count = request.user.notifications.filter(is_read=False).count()
            return {'notification_count': count}
    except Exception:
        pass
    return {'notification_count': 0}