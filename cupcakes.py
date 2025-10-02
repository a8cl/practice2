amount = int(input("введите число пироженок: "))

def print_back_report(amount):
    if amount % 5 == 0 and amount % 3 == 0:
        return print(amount, "- расфасуем по 3 или по 5")
    if amount % 5 == 0:
        return print(amount, "- расфасуем по 5")
    if amount % 3 == 0:
        return print(amount, "- расфасуем по 3")
    return print(amount, "- не заказываем!")
    
print_back_report(amount)