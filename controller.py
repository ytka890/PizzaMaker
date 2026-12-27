from datetime import *
import time
import inform
import SCYFR
import views

def get_drink_categories(age):
    if age >= 14:
        return ("соки", "чай", "вода", "газировка")
    return ("соки", "чай", "вода")

def fordrinks(*args):
    available_drinks = {}
    counter = 1
    print("\n--- Доступные напитки ---")
    for category in args:
        category_drinks = inform.drinks.get(category, {})
        for name, price in category_drinks.items():
            print(f"{counter}. {name} ({category}) — {price} руб.")
            available_drinks[name] = price
            counter += 1
    return available_drinks

def choose_drinks(user_age):
    categories = get_drink_categories(user_age)
    available_drinks = fordrinks(*categories)
    chosen = views.ask_drink_choice()
    
    drinks_total = 0
    added_drinks = []
    for drink in chosen:
        if drink in available_drinks:
            drinks_total += available_drinks[drink]
            added_drinks.append(drink)
        else:
            views.show_error(f"Напиток '{drink}' недоступен или отсутствует в меню.")
    return added_drinks, drinks_total

def handle_make_pizza(user_age):
    succes, msg = inform.start_pizza()
    if not succes:
        views.show_error(msg)
        return
    views.show_message(msg)
    chosen_toppings = views.ask_topping(inform.Avalable_toppings)
    for topping in chosen_toppings:
        if topping:
            ok, top_msg = inform.add_topping(topping)
            if ok:
                views.show_message(top_msg)
            else:
                views.show_error(top_msg)

    added_drinks, drinks_total = choose_drinks(user_age)
    total_price = 300 + drinks_total

    views.show_message('Отправляем пиццу в печь...')
    baked, res = inform.bake_pizza()
    if baked:
        views.show_finished_pizza(res)
        order_name = 'Своя пицца' + (f" + {', '.join(added_drinks)}" if added_drinks else "")
        inform.add_order_to_history(order_name, price=total_price, ingredients=res)
        views.show_message(f"Итоговая стоимость: {total_price} руб.")
    else:
        views.show_error(res)

def handle_show_status():
    current_state = inform.get_status()
    views.show_status(current_state)

def handle_restock():
    password = views.ask_password()
    if SCYFR.check_admin_password(password):
        msg = inform.restock_ingredients()
        views.show_message(msg)
    else:
        views.show_error('Неверный пароль! Доступ к пополнению запасов запрещён.')

def menu_two(user_age):
    total = 0
    views.show_seconds_menu()
    a = views.ask_sec_menu_choice()
    if a == 2:
        handle_make_pizza(user_age)
    elif a == 1:
        print("Меню")
        views.show_pizza_menu()
        b = views.ask_pizza_choice()
        ordered_pizzas = []
        for pizza in b:
            if pizza in inform.Pizza:
                total += inform.Pizza[pizza]
                ordered_pizzas.append(pizza)
            else:
                print(f"Пиццы '{pizza}' нет в меню")
        
        if not ordered_pizzas:
            views.show_error("Не выбрано ни одной пиццы из меню.")
            return

        added_drinks, drinks_total = choose_drinks(user_age)
        total += drinks_total

        print(f"Цена вашего заказа: {total} руб.")
        views.show_message('Разогрев печи...')
        time.sleep(2)
        views.show_message('Отправляем пиццу в печь...')
        time.sleep(2)
        views.show_message('Готовится...')
        time.sleep(2)
        inform.bake_Menupizza()
        views.show_message('Готово')
        
        full_order = ordered_pizzas + added_drinks
        inform.add_order_to_history(full_order, price=total)
    else:
        print("Неизвестная команда")

def auth_user():
    while True:
        views.show_auth_menu()
        choice = views.ask_menu_choice()
        if choice == '1':
            login, password = views.ask_credentials()
            ok, msg, age = SCYFR.login_user(login, password)
            if ok:
                views.show_message(msg)
                return login, age
            views.show_error(msg)
        elif choice == '2':
            age = views.ask_age()
            if age is None or age <= 0:
                views.show_error('Введите корректный возраст.')
                continue
            login, password = views.ask_credentials()
            if not login or not password:
                views.show_error('Логин и пароль не могут быть пустыми')
                continue
            ok, msg = SCYFR.register_user(login, password, age)
            if ok:
                views.show_message(msg)
                return login, age
            views.show_error(msg)
        elif choice == '0':
            return None, None
        else:
            views.show_error('Неизвестная команда')

def run_robot():
    current_user, user_age = auth_user()
    if not current_user:
        views.show_message('Выключение системы...')
        return
    views.show_menu()
    while True:
        choice = views.ask_menu_choice()
        if choice == '1':
            menu_two(user_age)
        elif choice == '2':
            handle_show_status()
        elif choice == '3':
            handle_restock()
        elif choice == '4':
            history = inform.get_order_history()
            views.show_order_history(history)
        elif choice == '0':
            views.show_message('Выключение системы...')
            break
        else:
            views.show_error('Неизвестная команда')
        views.show_menu()
