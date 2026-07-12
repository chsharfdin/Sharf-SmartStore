from .cart_utils import get_or_create_cart


def cart_summary(request):
    """Makes cart item count / subtotal available in every template (navbar icon)."""
    try:
        cart = get_or_create_cart(request)
        return {'nav_cart_total_items': cart.total_items, 'nav_cart_subtotal': cart.subtotal}
    except Exception:
        return {'nav_cart_total_items': 0, 'nav_cart_subtotal': 0}
