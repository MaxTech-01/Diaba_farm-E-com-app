from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from store.models import Products
from .cart import Cart


# Create your views here.


def cart_summary(request):
    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quants
    totals = cart.cart_total()
    return render(request, 'cart/cart_summary.html', {'cart_products': cart_products, 'quantities': quantities, 'totals': totals})


def cart_add(request):
    cart = Cart(request)  # get the cart
    # test for POST
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        # look up project in the database
        product = get_object_or_404(Products, id=product_id)
        # save or add to session
        cart.add(product=product, quantity=product_qty)
        # get cart quantity
        cart_quantity = len(cart)
        # return a response
        response = JsonResponse({'qty:': cart_quantity})
        messages.success(request, 'Cart Item Added Successfully!')
        # response = JsonResponse({'Product Name:': product.name})
        return response
    # return render(request, 'cart/cart_add.html', {})


def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        # update te cart
        cart.delete(product=product_id)
        response = JsonResponse({'product:': product_id})
        messages.success(request, 'Cart Item Deleted successfully!')
        return response

    # return render(request, 'cart_delete.html', {})


def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        # update te cart
        cart.update(product=product_id, quantity=product_qty)
        response = JsonResponse({'qty:': product_qty})
        messages.success(request, 'Cart Item Updated Successful..!')
        return response
