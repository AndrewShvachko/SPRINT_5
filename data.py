import random
import string

def generate_email():
    return f"Andrew_Shvacko_31_{random.randint(100,999)}@yandex.ru"

def generate_password(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k= length))

def generate_name():
    return 'Test User'

