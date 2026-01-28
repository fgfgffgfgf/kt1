import random
print('ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!')
end = 0
while end < 3:
    phrase = input()
    if phrase == phrase.upper():
        if phrase == 'ПОКА!.':
            end += 1
        else:
            year = random.randint(1930, 1950)
            print(f'НЕТ, НИ РАЗУ С {year} ГОДА!.')
    elif phrase == phrase.lower():
        print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!,")
        end=0
print("ДО СВИДАНИЯ, МИЛЫЙ!")
