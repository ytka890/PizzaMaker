import base64
import json

ADMIN_PASSWORD = 'QURNSU4yNjI3Q09PTA=='
USERS_FILE = 'users.json'
#ADMIN2627COOL

def sycol(encoded_str):
  decoded_bytes = base64.b64decode(encoded_str)
  return decoded_bytes.decode('utf-8')


def check_admin_password(password):
  return password == sycol(ADMIN_PASSWORD)


def encode_password(password):
  return base64.b64encode(password.encode('utf-8')).decode('utf-8')


def load_users():
  try:
    with open(USERS_FILE, 'r', encoding='utf-8') as f:
      return json.load(f)
  except (FileNotFoundError, json.JSONDecodeError):
    return {}


def save_users(users):
  with open(USERS_FILE, 'w', encoding='utf-8') as f:
    json.dump(users, f, ensure_ascii=False, indent=4)


def register_user(login, password):
  users = load_users()
  if login in users:
    return False, 'Пользователь с таким логином уже существует'
  users[login] = encode_password(password)
  save_users(users)
  return True, f"Аккаунт '{login}' успешно создан!"


def login_user(login, password):
  users = load_users()
  if login not in users:
    return False, 'Пользователь не найден'
  if sycol(users[login]) != password:
    return False, 'Неверный пароль'
  return True, f'Добро пожаловать, {login}!'
