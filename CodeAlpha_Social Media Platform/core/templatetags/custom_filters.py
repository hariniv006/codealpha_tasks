from django import template
from core.models import Like

register = template.Library()

@register.filter
def is_liked_by(post, user):
    """Check if a post is liked by a specific user"""
    if user.is_authenticated:
        return Like.objects.filter(post=post, user=user).exists()
    return False

@register.filter
def get_like_count(post):
    """Get the number of likes for a post"""
    return post.get_likes_count()