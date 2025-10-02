encrypted_text = ""
ru_alph_lower = "абвгдеёжзийклмнопрстуфхцчшщъыьэюяабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
ru_alph_capital = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
en_alph_lower = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
en_alph_capital = "ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ"

#def getlanguage(string):
# получает на фход строку символов
# на выходе выдает 'ru' или 'en' в зависимости от соотношения английских и русских букв в строке
#    ru = 0
#    en = 0
#    for i in string:
#        if i in ru_alph:
#            ru += 1
#        if i in en_alph:
#            en += 1
#    if ru > en:
#        return "ru"
#    elif ru < en:
#        return "en"
#    else: return "ru"

def symbol_replace(symbol, k):
# получает на вход символ и то, на сколько его нужно сместить
# возвращает смещенный символ
    if symbol in ru_alph_lower:
        return ru_alph_lower[ru_alph_lower.find(symbol) + k]
    if symbol in ru_alph_capital:
        return ru_alph_capital[ru_alph_capital.find(symbol) + k]
    if symbol in en_alph_lower:
        return en_alph_lower[en_alph_lower.find(symbol) + k]
    if symbol in en_alph_capital:
        return en_alph_capital[en_alph_capital.find(symbol) + k]
    return symbol


text = input("ведите текст: ")
k = int(input("введите ключ: ")) #k - ключ, то, на сколько сдвигать символ
mode = int(input("выберите режим шифровать(1)/дешифровать(2): "))

if mode == 2:
    k = k * (-1)

for symbol in text:
    encrypted_text = encrypted_text + symbol_replace(symbol, k)

print(encrypted_text)