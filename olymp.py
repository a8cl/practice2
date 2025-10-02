scores = list(map(int, input("список баллов: ").replace(",", "").split()))
student_score = int(input("балл студента: "))

def check_winners(scores, student_score):
# получает на вход список баллов участников и балл студента
# выводит "Вы в тройке победителей!", если балл студента попал в топ 3
# иначе выводит "Вы не попали в тройку победителей."
    if (student_score == sorted(scores, reverse=True)[0] or
        student_score == sorted(scores, reverse=True)[1] or
        student_score == sorted(scores, reverse=True)[2]):
        return print("Вы в тройке победителей!")
    return print("Вы не попали в тройку победителей.")

check_winners(scores, student_score)