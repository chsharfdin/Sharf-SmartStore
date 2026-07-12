from .models import Cart


def get_or_create_cart(request):
    """Returns the active cart for a logged-in user or anonymous session,
    merging any session cart into the user cart on login."""
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)

        # Merge session cart (from before login) into the user cart
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        session_cart = Cart.objects.filter(session_key=session_key).exclude(pk=cart.pk).first()
        if session_cart:
            for item in session_cart.items.all():
                existing = cart.items.filter(product=item.product).first()
                if existing:
                    existing.quantity += item.quantity
                    existing.save()
                else:
                    item.cart = cart
                    item.save()
            session_cart.delete()

        return cart
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart, _ = Cart.objects.get_or_create(session_key=session_key, user=None)
        return cart
