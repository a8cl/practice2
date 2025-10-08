import random
# для генерации пароля

ascii_lowercase = "abcdefghijklmnopqrstuvwxyz"
ascii_uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
special_characters = "!@#$%^&*"
# символы, которые будут использоваться в пароле



def generate_password(length, use_uppercase, use_lowercase, use_special_characters, use_numbers):
# получает на вход 5 параметров:
# 1 - длинна будущего пароля в int
# 2 - 5 параметры True/False для верхнего регистра, нижнего регистра, спец. символов, цифр
# на выходе выдает строку - готовый пароль, сответствующий условиям

    characters = ""
    if use_uppercase:
        characters += ascii_uppercase
    if use_lowercase:
        characters += ascii_lowercase
    if use_special_characters:
        characters += special_characters
    if use_numbers:
        characters += digits
    password = "".join(random.choice(characters) for i in range(length))
    return password



length = 16 # отвечает за длинну будущего пароля
upper = True # отвечает будут ли использоваться символы верхнего регистра
lower = True # отвечает будут ли использоваться символы нижнего регистра
specials = True # отвечает будут ли использоваться спец. символы
numbers = True # отвечает будут ли использоваться цифры
exist = 0 # отвечает выводить ли созданный пароль при обновлении настроек

while True:
    print("\n\n\n\n\n\n\nНастройки пароля:"\
    "\n1) длина:.........................", length,\
    "\n2) наличие верхнего регистра:.....", upper,\
    "\n3) наличие нижнего регистра:......", lower,\
    "\n4) наличие спец символов:.........", specials,\
    "\n5) наличие цифр:..................", numbers,\
    "\n6) сгенерировать пароль")
    if exist:
        print("ваш пароль:", passcode)

    uchoice = input("введите номер строки, чтобы выбрать ее, и через пробел впишите новое значение (1/0 для срок 2-5): ").split()
    action = int(uchoice[0])

    if len(uchoice) == 2:
        value = int(uchoice[1])
    else:
        value = 0

    exist = 0
    if action == 1:
        length = value
    if action == 2:
        upper = True if value == 1 else False
    if action == 3:
        lower = True if value == 1 else False
    if action == 4:
        specials = True if value == 1 else False
    if action == 5:
        numbers = True if value == 1 else False
    if action == 6:
        passcode = generate_password(length, upper, lower, specials, numbers)
        exist = 1