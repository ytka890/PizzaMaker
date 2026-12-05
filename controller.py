import time
import json
from datetime import*
import main
import views
import SCYFR
import time
import main
import SCYFR
import views



def handle_make_pizza():
    succes, msg = main.start_pizza()
    if not succes:
        views.show_error(msg)
        return
    views.show_message(msg)
    chosen_toppings = views.ask_topping(main.Avalable_toppings)

    for topping in chosen_toppings:
        if topping:
            ok, top_msg = main.add_topping(topping)
            if ok:
                views.show_message(top_msg)
            else:
                views.show_error(top_msg)

    views.show_message('Отправляем пиццу в печь...')
    baked, res = main.bake_pizza()
    if baked:
        views.show_finished_pizza(res)
        main.add_order_to_history('Своя пицца', price=300, ingredients=res)

    else:
        views.show_error(res)


def handle_show_status():
    current_state = main.get_status()
    views.show_status(current_state)


def handle_restock():
    password = views.ask_password()
    if SCYFR.check_admin_password(password):
        msg = main.restock_ingredients()
        views.show_message(msg)
    else:
        views.show_error('Неверный пароль! Доступ к пополнению запасов запрещён.')

def menu_two():
    total = 0
    views.show_seconds_menu()
    a = views.ask_sec_menu_choice()
    if a == 2:
        handle_make_pizza()
    elif a == 1:
        print("Меню")
        views.show_pizza_menu()
        b = views.ask_pizza_choice()
        total = total + main.Pizza[b]
        print(f"Цена вашего заказа: {total} руб.")
        views.show_message('Разогрев печи...')
        time.sleep(2)
        views.show_message('Отправляем пиццу в печь...')
        time.sleep(2)
        views.show_message('Готовится...')
        time.sleep(2)
        main.bake_Menupizza()
        views.show_message('Готово')
        main.add_order_to_history(b, price=total)
    else:
        print("Неизвестная команда")

def run_robot():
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
            history = main.get_order_history()
            views.show_order_history(history)

        elif choice == '0':
            views.show_message('Выключение системы...')
            break
        else:
            views.show_error('Неизвестная команда')
        views.show_menu()

def auth_user():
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
