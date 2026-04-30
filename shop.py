# Орындаған: Чопанов Самат
# Тақырыбы: Интернет-дүкен (Консольдік нұсқа)

products = {
    "Смартфон": 150000,
    "Ноутбук": 350000,
    "Құлаққап": 25000,
    "Тінтуір": 5000
}

cart = []

def show_menu():
    print("\n--- Тауарлар тізімі ---")
    for name, price in products.items():
        print(f"{name}: {price} тг")

def add_to_cart(item_name):
    if item_name in products:
        cart.append(item_name)
        print(f"{item_name} себетке қосылды!")
    else:
        print("Мұндай тауар жоқ.")

def checkout():
    total = sum(products[item] for item in cart)
    print("\n--- Сіздің тапсырысыңыз ---")
    for item in cart:
        print(f"- {item}")
    print(f"Жалпы сомасы: {total} тг")

# Сатып алу процесі
show_menu()
add_to_cart("Смартфон")
add_to_cart("Құлаққап")
checkout()