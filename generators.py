import random
import string

def generate_email():
    my_email = 'valeriia_gushchina_57' + str(random.randint(100, 999)) + '@yandex.ru'
    return my_email

def generate_password(length=8):
    characters = string.ascii_letters + string.digits
    my_password = ""
    for i in range(length):
        my_password += random.choice(characters)
    return my_password
