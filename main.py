class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, name, price, quantity):
        if name in self.items:
            self.items[name]['quantity'] += quantity
        else:
            self.items[name] = {'price': price, 'quantity': quantity}

    def get_total(self):
        total = 0
        for item in self.items.values():
            total += item['price'] * item['quantity']
        return total

# Misol:
cart = ShoppingCart()
cart.add_item('Apple', 1.00, 2)
cart.add_item('Banana', 0.50, 3)
cart.add_item('Apple', 1.00, 1)  # Qo'shish uchun mavjud bo'lgan mahsulotga qo'shish
print(cart.get_total())  # 5.00
