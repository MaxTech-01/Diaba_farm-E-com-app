from .cart import Cart


def cart(request):
    # return the default data from our Cart
    return {'cart': Cart(request)}

# make sure that you make django know that the session exist  bay adding it
# ('cart.context_processors.cart') in the settings.py templates area
