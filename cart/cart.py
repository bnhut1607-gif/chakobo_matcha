"""
Logic giỏ hàng lưu trong session
"""

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, item_id, name, price, quantity=1, item_type='product'):
        key = f"{item_type}_{item_id}"
        if key in self.cart:
            self.cart[key]['quantity'] += quantity
        else:
            self.cart[key] = {
                'id': item_id,
                'type': item_type,
                'name': name,
                'price': int(price),
                'quantity': quantity,
            }
        self.save()

    def update(self, key, quantity):
        if key in self.cart:
            if quantity <= 0:
                del self.cart[key]
            else:
                self.cart[key]['quantity'] = quantity
            self.save()

    def remove(self, key):
        if key in self.cart:
            del self.cart[key]
            self.save()

    def save(self):
        self.session.modified = True

    def clear(self):
        self.session['cart'] = {}
        self.session.modified = True

    def __iter__(self):
        for key, item in self.cart.items():
            yield {
                'key': key,
                'id': item['id'],
                'type': item['type'],
                'name': item['name'],
                'price': item['price'],
                'quantity': item['quantity'],
                'subtotal': item['price'] * item['quantity'],
            }

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total(self):
        return sum(item['price'] * item['quantity'] for item in self.cart.values())

    def get_count(self):
        return len(self)
