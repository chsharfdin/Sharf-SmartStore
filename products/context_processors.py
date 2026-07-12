from .models import Category


def category_list(request):
    """Makes the active category list available to every template (used in navbar)."""
    return {
        'nav_categories': Category.objects.filter(is_active=True)
    }
