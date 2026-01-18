import json
from django.contrib.auth.forms import AuthenticationForm  # <-- Import the form
# (for using created login and logout view)
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.db.models import Q
from django.contrib.auth import get_user_model
from cart.cart import Cart
from payment.form import ShippingForm
from payment.models import ShippingAddress
from .models import Products, Category, Profile
from .forms import SignUpForm, UpdateUserForm, ChangePasswordForm, UserInfoForm


# this form is for django to be able to use my template design for django inbuild loginview
# from .forms import UserRegisterForm, ProfileUpdateForm, UserUpdateForm
User = get_user_model()

# Create your views here.


def search(request):
    # to check if they fill the form
    if request.method == "POST":
        searched = request.POST["searched"]  # Q is for multi query
        searched = Products.objects.filter(
            Q(name__icontains=searched) | Q(description__icontains=searched))
        if not searched:
            messages.success(
                request, "That product does not exist please try another product")
            return render(request, 'store/search.html', {})
        else:
            return render(request, "store/search.html", {"searched": searched})
    else:
        return render(request, "store/search.html", {})


def update_info(request):
    # check if user has account
    if request.user.is_authenticated:
        current_user, _ = Profile.objects.get_or_create(user=request.user)
        shipping_user, _ = ShippingAddress.objects.get_or_create(
            shipping_user=request.user)
        # current_user = Profile.objects.get(user__id=request.user.id)
        # shipping_user = ShippingAddress.objects.get(
        #   shipping_user=request.user.id)
        # create a form
        info_form = UserInfoForm(request.POST or None, instance=current_user)
        shipping_form = ShippingForm(
            request.POST or None, instance=shipping_user)
        if info_form.is_valid() or shipping_form.is_valid():
            current_user = info_form.save()
            shipping_user = shipping_form.save()
            messages.success(
                request, 'Your Info Has Been Updated!')
            return redirect('home')
        return render(request, 'store/update_info.html', {'info_form': info_form, 'shipping_form': shipping_form})
    else:
        messages.success(
            request, 'You Must Be Logged In To Access The Page!')
        return redirect('home')


def update_password(request):
    # check if user has account
    if request.user.is_authenticated:
        current_user = request.user
        # if they feel out the form
        if request.method == 'POST':
            form = ChangePasswordForm(current_user, request.POST)
            # check if the form is valid
            if form.is_valid():
                form.save()
                messages.success(
                    request, 'Your Password Has Being Updated  Successful, Please Login!')
                return redirect('login')
            else:
                for error in list(form.errors.values()):
                    messages.error(request, error)
                    return redirect('update_password')

        else:
            form = ChangePasswordForm(current_user)
            return render(request, 'store/update_password.html', {'form': form})
    else:
        messages.success(
            request, 'You Must Be Logged In To Access The Page!')
        return redirect('home')


def update_user(request):
    # check if user has account
    if request.user.is_authenticated:
        current_user = User.objects.get(id=request.user.id)
        # create a form
        user_form = UpdateUserForm(request.POST or None, instance=current_user)
        if user_form.is_valid():
            current_user = user_form.save()
            login(request, current_user)
            messages.success(
                request, 'You Have Successfully Update Your Account!')
            return redirect('home')
        return render(request, 'store/update_user.html', {'user_form': user_form})
    else:
        messages.success(
            request, 'You Must Be Logged In To Access The Page!')
        return redirect('home')


def category_summary(request):
    category = Category.objects.all()
    return render(request, 'store/category_summary.html', {'categories': category})


def categories(request, category_slug):
    category_slug = category_slug.replace('_', ' ')
    category_slug = category_slug.strip()
    try:
        category = Category.objects.get(name=category_slug)
        category_products = Products.objects.filter(category=category)
        return render(request, "store/category.html", {'products': category_products, 'category': category})
    except Category.DoesNotExist:
        messages.success(request, ("That Category Doesn't Exist"))
        return redirect('home')


def products(request, pk):
    product = Products.objects.get(id=pk)
    return render(request, "store/product.html", {'product': product})


def register_user(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            # log in user
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(
                request, ("Pls Fill Out This Form"))
            return redirect('update_info')

        messages.error(
            request, ("Ooops There Was A Problem Registering, Please Try Again"))
        # return redirect('register')
    else:
        form = SignUpForm()
    return render(request, 'store/register.html', {'form': form})


def home(request):
    home_products = Products.objects.all()
    return render(request, 'store/home.html', {'products': home_products})


def about(request):
    return render(request, 'store/about.html', {})


# if you dont want use in build log auth


# if yoy want use this custom view then edit login page
'''
def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, ('you have been logged In Successful'))
            return redirect('home')
        else:
            messages.success(request, ('Unable To Log in'))
            return redirect('home')
    else:
        return render(request, 'store/login.html', {})
'''


def login_user(request):
    if request.method == "POST":
        # 1. Instantiate the form with the POST data
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            # 2. Authentication is handled by form.get_user() if valid
            user = form.get_user()
            login(request, user)
            current_user = Profile.objects.get(user__id=request.user.id)
            saved_cart = current_user.old_cart
            if saved_cart:
                converted_cart = json.loads(saved_cart)
                cart = Cart(request)
                for key, value in converted_cart.items():
                    cart.db_add(product=key, quantity=value)

            messages.success(request, 'You have been logged in successfully!')
            return redirect('home')

        else:
            # 3. If invalid (bad credentials), re-render the form with errors
            messages.error(
                request, 'Invalid username or password. Please try again.')
            # The form object already contains the errors now
            return render(request, 'store/login.html', {'form': form})

    else:
        # 4. Handle GET request: Display a fresh, empty form
        form = AuthenticationForm()  # <-- Create an empty form instance
        # <-- Pass it here!
        return render(request, 'store/login.html', {'form': form})


def logout_user(request):
    logout(request)
    messages.success(request, ('you have been logged out'))
    return redirect('home')
