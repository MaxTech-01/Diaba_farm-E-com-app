import datetime
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from cart.cart import Cart
from store.models import Profile, Products
from .form import ShippingForm, PaymentForm
from .models import ShippingAddress, Order, OrderItem


# Create your views here.
User = get_user_model()


def orders(request, pk):
    if request.user.is_authenticated and request.user.is_superuser:
        order = Order.objects.get(id=pk)
        items = OrderItem.objects.filter(order=pk)
        # to chwck if the button is clicked
        if request.POST:
            status = request.POST.get('shipping_status')
            # check if true or false
            if status == "true":
                order = Order.objects.filter(id=pk)
                # update status
                now = datetime.datetime.now()
                order.update(shipped=True, date_shipped=now)
            else:
                order = Order.objects.filter(id=pk)
                order.update(shipped=False)
            messages.success(request, 'Shipping Status Updated!')
            return redirect('home')
        return render(request, 'payment/orders.html', {'order': order, "items": items})
    else:
        messages.success(request, 'Access Denied!')
        return redirect('home')


def not_shipped_dash(request):
    if request.user.is_authenticated and request.user.is_superuser:
        not_shipped_order = Order.objects.filter(shipped=False)
        if request.POST:
            status = request.POST.get('shipping_status')
            num = request.POST['num']
            order = Order.objects.filter(id=num)
            now = datetime.datetime.now()
            order.update(shipped=True, date_shipped=now)
            messages.success(request, 'Shipping Status Updated!')
            return redirect('home')
        return render(request, 'payment/not_shipped_dash.html', {'orders': not_shipped_order})
    else:
        messages.success(request, 'Access Denied!')
        return redirect('home')


def shipped_dash(request):
    if request.user.is_authenticated and request.user.is_superuser:
        order = Order.objects.filter(shipped=True)
        if request.POST:
            status = request.POST.get('shipping_status')
            num = request.POST['num']
            order = Order.objects.filter(id=num)
            now = datetime.datetime.now()
            order.update(shipped=False)
            messages.success(request, 'Shipping Status Updated!')
            return redirect('home')
        return render(request, 'payment/shipped_dash.html', {"orders": order})
    else:
        messages.success(request, 'Access Denied!')
        return redirect('home')


def process_order(request):
    if request.POST:
        cart = Cart(request)
        cart_products = cart.get_prods
        quantities = cart.get_quants
        totals = cart.cart_total()
        # get biling ibfo from billing info page
        payment_form = PaymentForm(request.POST or None)
        my_shipping = request.session.get('my_shipping')
        ##
        full_name = my_shipping['shipping_full_name']
        email = my_shipping['shipping_email']
        amount_paid = totals
        # create shipping address from session info
        shipping_address = f'{my_shipping["shipping_address1"]}\n {my_shipping["shipping_address2"]}\n {my_shipping["shipping_city"]}\n {my_shipping["shipping_state"]}\n {my_shipping["shipping_zipcode"]}\n {my_shipping["shipping_country"]}\n'

        # get other neeeded info and make sure the user is looged in
        if request.user.is_authenticated:
            user = request.user
            create_order = Order(
                user=user, full_name=full_name, email=email, shipping_address=shipping_address, amount_paid=amount_paid)
            create_order.save()
            # to add order items * get order id
            order_id = create_order.pk
            # get products stuff from cart_products in process_order method
            for product in cart_products():
                product_id = product.id
                if product.is_sale:  # all this fields is coming from the cart info in process_order method
                    price = product.sale_price
                else:
                    price = product.price
                for key, value in quantities().items():
                    if int(key) == product.id:
                        # create order item
                        create_order_item = OrderItem(
                            order_id=order_id, products_id=product_id, user=user, quantity=value, price=price)
                        create_order_item.save()
            # to clear the cart after processing order
            for key in list(request.session.keys()):
                if key == "session_key":
                    del request.session[key]
          # delete cart from database [old cart fiekd]
            # get the user
            current_user = Profile.objects.filter(user__id=request.user.id)
            # delete the cart
            current_user.update(old_cart="")

            messages.success(request, 'Order Placed!')
            return redirect('home')
        else:
            create_order = Order(
                user=user, full_name=full_name, email=email, shipping_address=shipping_address, amount_paid=amount_paid)

            create_order.save()
            # to add order items * get order id
            order_id = create_order.pk
            # get products stuff from cart_products in process_order method
            for product in cart_products():
                product_id = product.id
                if product.is_sale:  # all this fields is coming from the cart info in process_order method
                    price = product.sale_price
                else:
                    price = product.price
                for key, value in quantities().items():
                    if int(key) == product.id:
                        # create order item
                        create_order_item = OrderItem(
                            order_id=order_id, product_id=product_id, quantity=value, price=price)
                        create_order_item.save()
             # to clear the cart after processing order
            for key in list(request.session.keys()):
                if key == "session_key":
                    del request.session[key]
            messages.success(request, 'Order Placed!')
            return redirect('home')

    else:
        messages.success(request, 'Access Denied!')
        return redirect('home')


def billing_info(request):

    if request.POST:
        cart = Cart(request)
        cart_products = cart.get_prods
        quantities = cart.get_quants
        totals = cart.cart_total

        # create a session with shipping info
        my_shipping = request.POST
        request.session['my_shipping'] = my_shipping

        if request.user.is_authenticated:
            billing_form = PaymentForm()
            return render(request, 'payment/billing_info.html', {'cart_products': cart_products, 'quantities': quantities, 'totals': totals, 'shipping_info': request.POST, 'billing_form': billing_form})
        else:
            return render(request, 'payment/billing_info.html', {'cart_products': cart_products, 'quantities': quantities, 'totals': totals, 'shipping_info': request.POST})
    else:
        messages.success(request, 'Access Denied!')
        return redirect('home')


def checkout(request):
    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quants
    totals = cart.cart_total
    if request.user.is_authenticated:
        shipping_user = ShippingAddress.objects.get(
            shipping_user=request.user.id)
        shipping_form = ShippingForm(
            request.POST or None, instance=shipping_user)
        return render(request, 'payment/checkout.html', {'cart_products': cart_products, 'quantities': quantities, 'totals': totals, 'shipping_form': shipping_form})
    else:
        shipping_form = ShippingForm(
            request.POST or None)
        return render(request, 'payment/checkout.html', {'cart_products': cart_products, 'quantities': quantities, 'totals': totals, 'shipping_form': shipping_form})


def payment_success(request):
    return render(request, 'payment/payment_success.html', {})
