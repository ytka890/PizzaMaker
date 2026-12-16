from datetime import*
import time
import inform
import SCYFR

def handle_make_pizza():
    import views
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

    views.show_message('Отправляем пиццу в печь...')
    baked, res = inform.bake_pizza()
    if baked:
        views.show_finished_pizza(res)
        inform.add_order_to_history('Своя пицца', price=300, ingredients=res)

    else:
        views.show_error(res)


def handle_show_status():
    import views
    current_state = inform.get_status()
    views.show_status(current_state)


def handle_restock():
    import views
    password = views.ask_password()
    if SCYFR.check_admin_password(password):
        msg = inform.restock_ingredients()
        views.show_message(msg)
    else:
        views.show_error('Неверный пароль! Доступ к пополнению запасов запрещён.')

def menu_two():
    import views
    total = 0
    views.show_seconds_menu()
    a = views.ask_sec_menu_choice()
    if a == 2:
        handle_make_pizza()
    elif a == 1:
        print("Меню")
        views.show_pizza_menu()
        b = views.ask_pizza_choice()
        for pizza in b:
            if pizza in inform.Pizza:
                total = total + inform.Pizza[pizza]
            else:
                print(f"Пиццы '{pizza}' нет в меню")

        print(f"Цена вашего заказа: {total} руб.")
        views.show_message('Разогрев печи...')
        time.sleep(2)
        views.show_message('Отправляем пиццу в печь...')
        time.sleep(2)
        views.show_message('Готовится...')
        time.sleep(2)
        inform.bake_Menupizza()
        views.show_message('Готово')
        inform.add_order_to_history(b, price=total)
    else:
        print("Неизвестная команда")


def run_robot():
    import views
    current_user = auth_user()
    if not current_user:
            views.show_message('Выключение системы...')
            return
    views.show_menu()
    while True:
                choice = views.ask_menu_choice()
                if choice == '1':
                    menu_two()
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

def auth_user():
    import views
    while True:
        views.show_auth_menu()
        choice = views.ask_menu_choice()
        if choice == '1':
            login, password = views.ask_credentials()
            ok, msg = SCYFR.login_user(login, password)
            if ok:
                views.show_message(msg)
                return login
            views.show_error(msg)
        elif choice == '2':
            age = views.ask_age()
            if age is None or age < 14:
                views.show_error('Доступ запрещён по возрастному ограничению (от 14 лет).')
                return None
            login, password = views.ask_credentials()
            if not login or not password:
                views.show_error('Логин и пароль не могут быть пустыми')
                continue
            ok, msg = SCYFR.register_user(login, password)
            if ok:
                views.show_message(msg)
                return login
            views.show_error(msg)
        elif choice == '0':
            return None
        else:
            views.show_error('Неизвестная команда')


def fordrinks(*args):
    counter = 1
    for category in args:
        category_drinks = inform.drinks.get(category, {})
        for name, price in category_drinks.items():
            print(f"{counter}. {name} — {price} руб.")
            counter += 1

