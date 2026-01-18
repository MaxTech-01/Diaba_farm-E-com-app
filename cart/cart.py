from store.models import Products, Profile


class Cart():
    def __init__(self, request):
        self.session = request.session
        self.request = request
        # get the current session key if it exist
        cart = self.session.get('session_key')
# if the user is new, create new session
        if 'session_key' not in request.session:
            cart = self.session['session_key'] = {}
# to make sure that cart is available in all pages of the website
        self.cart = cart

    def add(self, product, quantity):
        product_id = str(product.id)
        product_qty = str(quantity)
        if product_id in self.cart:
            pass
        else:
            # self.cart[product_id] = {'price': str(product.price)}
            self.cart[product_id] = int(product_qty)
        self.session.modified = True

        if self.request.user.is_authenticated:
            current_user = Profile.objects.filter(
                user__id=self.request.user.id)
            # to convert (' ') to (" ")
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
            # save the carty in the profile model
            current_user.update(old_cart=str(carty))

    def __len__(self):
        return len(self.cart)

    def get_prods(self):
        # get all the id in the cart and assigns it to product_ids
        product_ids = self.cart.keys()
        # use ids to look up product in the database
        products = Products.objects.filter(id__in=product_ids)
        return products

    def get_quants(self):
        quantities = self.cart
        return quantities

    def update(self, product, quantity):
        product_id = str(product)
        product_qty = int(quantity)
        # get the cart
        ourcart = self.cart
        # update the dictionary/cart
        ourcart[product_id] = product_qty
        self.session.modified = True
        if self.request.user.is_authenticated:
            current_user = Profile.objects.filter(
                user__id=self.request.user.id)
            # to convert (' ') to (" ")
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
            # save the carty in the profile model
            current_user.update(old_cart=str(carty))
        thing = self.cart
        return thing

    def delete(self, product):
        product_id = str(product)
        # to check if the product is in the cart
        if product_id in self.cart:
            del self.cart[product_id]
        self.session.modified = True
        if self.request.user.is_authenticated:
            current_user = Profile.objects.filter(
                user__id=self.request.user.id)
            # to convert (' ') to (" ")
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
            # save the carty in the profile model
            current_user.update(old_cart=str(carty))

    def cart_total(self):
        product_ids = self.cart.keys()
        products = Products.objects.filter(id__in=product_ids)
        quantities = self.cart
        total = 0
        for key, value in quantities.items():
            key = int(key)
            for product in products:
                if product.id == key:
                    if product.is_sale:
                        total = total + (product.sale_price * value)
                    else:
                        total = total + (product.price * value)
        return total

    def db_add(self, product, quantity):
        product = str(product)
        product_qty = str(quantity)
        if product in self.cart:
            pass
        else:
            # self.cart[product_id] = {'price': str(product.price)}
            self.cart[product] = int(product_qty)
        self.session.modified = True
        if self.request.user.is_authenticated:
            current_user = Profile.objects.filter(
                user__id=self.request.user.id)
            # to convert (' ') to (" ")
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
            # save the carty in the profile model
            current_user.update(old_cart=str(carty))
