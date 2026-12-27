import time

import inform

def decorator(inputer):
    def outer(*args, **kwargs):
        print(28 * '*')
        inputer(*args, **kwargs)
        print(28 * '*')

    return outer


@decorator
def show_welcome():
    print('Робот пиццемейкер запускается...')


show_welcome()


def show_menu():
    print('Выберите действие: \n'
          '1. Сделать заказ \n'
          '2. Посмотреть статус и запасы робота\n'
          '3. Пополнить счет\n'
          '4. Посмотреть историю\n'
          '0. Выключить робота')


time.sleep(2)
print('Робот запущен!')

@decorator
def show_status(robot_state):
    print('Текущий статус робота\n'
          f'Состояние - {robot_state["status"]}\n'
          f'Температура печи - {robot_state["temp"]}°C\n'
          f'Выполнено заказов - {robot_state["orders_completed"]}\n'
          f'Остатки ингредиентов: \n')
    for item, count in robot_state['ingredients'].items():
        print(f' - {item.capitalize()}: {count} шт.')

def show_seconds_menu():
    print("Выберете:",
        "1. Выбрать из меню",
        "2. Создать самому", sep='\n')

def ask_sec_menu_choice():
    try:
        return int(input('Ваш выбор: '))
    except ValueError:
        print("Ошибка введите число")
        return None



def ask_age():
    try:
        return int(input("Введите ваш возраст: ").strip())
    except ValueError:
        return None

def ask_drink_choice():
    raw = input("Введите названия напитков через запятую (или Enter, чтобы пропустить): ").strip()
    if not raw:
        return []
    return [item.strip().capitalize() for item in raw.split(",") if item.strip()]



def show_pizza_menu():
  for name, price in inform.Pizza.items():
    print(f" - {name}: {price} руб.")


def ask_pizza_choice():
    raw_list = input('Ваш выбор: ').split(",")
    clean_list = []

    for item in raw_list:
        clean_word = item.strip().capitalize()
        clean_list.append(clean_word)

    return clean_list


def ask_menu_choice():
    return input('Ваш выбор: ').strip()

def ask_topping(Available_toppings):
    print(f'Доступные топпинги - {", ".join(Available_toppings)}\n'
          f'Введите нужные ингредиенты через запятую или нажмите Enter для пропуска')
    raw_input = input('> ').strip().lower()

    if not raw_input:
        return []
    return [item.strip() for item in raw_input.split(',') if item.strip()]


def show_message(message):
    print(f'[Информация]: {message}')


def show_error(error_message):
    print(f'[Ошибка]: {error_message}')


def show_finished_pizza(ingredients_list):
    print("Пицца готова !\n"
          f'Состав - {", ".join(ingredients_list)}\n'
          'Приятного аппетита!')

def ask_password():
    return input('Введите пароль администратора: ').strip()

@decorator
def show_order_history(orders):
  print('История последних заказов (макс. 6):')
  if not orders:
    print(' - Пока нет выполненных заказов.')
    return
  for i, order in enumerate(orders, start=1):
    ing_text = (
        f' | Состав: {", ".join(order["ingredients"])}'
        if order['ingredients']
        else ''
    )
    print(
        f'{i}. [{order["time"]}] {order["pizza"]} — {order["price"]} руб.'
        f'{ing_text}'
    )
def show_auth_menu():
  print(
      "=== Авторизация ===\n"
      "1. Войти в аккаунт\n"
      "2. Зарегистрироваться\n"
      "0. Выход"
  )


def ask_credentials():
  login = input("Введите логин: ").strip()
  password = input("Введите пароль: ").strip()
  return login, password
