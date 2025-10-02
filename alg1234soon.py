num = int(input('введите число: '))

i = 9
dec = 0

while num > i * (dec + 1):
    dec += 1
    num = num - i * dec
    i = i * 10

chisl = ((num + dec) // (dec + 1))
indx = num - (chisl - 1) * (dec + 1)
number = 10**dec + (chisl - 1)
print('степень десятки:', dec,'      № числа в десятке:', chisl,'      индекс цифры в этом числе:', indx,'      само число:', number)
print('ответ:', str(number)[indx - 1])