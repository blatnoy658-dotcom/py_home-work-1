# 1
# name = input('What is your name? ')
# print('Greetings ' +  name + "!")
# print(f'Greetings {name}!')


# 2
# x = int(input('Enter the firsts number: '))
# y = int(input('Enter the second number: '))
# z = int(input('Enter the third number: '))
# print(f'The Sum of {x} + {y} + {z} = {x + y + z}')


# 3
#  a = float(input('Width: '))
#  b = float(input('Length '))
#  c = float(input('Height: '))
#  V = float(a * b * c)
#  print(f'The Volume of the room is {V}')


# 4
# C = int(input('Укажите градусы в Цельсиях '))
# F = C * 9 / 5 + 32
# print(f'{C} градусов в Цельсиях равно {F} градусам по Фаренгейту ')


# 5
# km = float(input("Введите расстояние в километрах: "))

# miles = km * 0.621371

# print(f"{km} км — это примерно {miles} миль.")


# 6
# a = int(input("Введите число a: "))
# b = int(input("Введите число b: "))
#
# print("a + b =", a + b)
# print("a - b =", a - b)
# print("a * b =", a * b)
#
# if b != 0:
#     print("a / b =", a / b)
#     print("a % b =", a % b)
# else:
#     print("a / b = ошибка (деление на ноль)")
#     print("a % b = ошибка (деление на ноль)")
#
# print("a ** b =", a ** b)

# 7

# n = int(input("Введите целое число: "))
#
# print("Следующее число:", n + 1)
# print("Предыдущее число:", n - 1)


# 8

# text = "\n".join([
#     "Twinkle, twinkle, little star,",
#     "      How I wonder what you are!",
#     "         Up above the world so high,",
#     "			Like a diamond in the sky.",
#     "Twinkle, twinkle, little star,",
#     "         How I wonder what you are"
# ])
#
# print(text)


# 9

# total_money = 1000
# quantity = 3
# price = 450
#
# print(f"У меня есть \n$"
#       f"{total_money} долларов,\n поэтому я могу купить \n"
#       f"{quantity} футбольных мяча за {price} долларов.")


# 9

# Total_money = 1000
# quantity = 3
# price = 450
#
# text = """ У меня есть {} долларов, поэтому я могу купить {} футбольных мяча за {} долларов.
# """.format(total_money, quantity, price)
#
# print(text.strip())


# 10

# students = int(input("Введите количество школьников: "))
# apples = int(input("Введите количество яблок: "))
#
# print(f"Каждый получит {apples // students} яблок(а)")
# print(f"Останется в корзине: {apples % students}")



# 11

# a = float(input("Введите первое число: "))
# b = float(input("Введите второе число: "))
#
# average = (a + b) / 2
#
# print(f"Среднее арифметическое двух чисел: {average}")

# 11

# a = float(input("Введите первое число: "))
# b = float(input("Введите второе число: "))
#
# average = (a + b) / 2
#
# print("Среднее арифметическое двух чисел: {}".format(average))


# 12

# n = int(input("Введите целое число n: "))
#
# total = n * (n + 1) // 2   # целочисленное деление, как и положено для суммы
#
# print(f"Сумма чисел от 1 до {n} равна {total}")

# 12

# n = int(input("Введите целое число n: "))
#
# total = 0
#
# for i in range(1, n + 1):
#     total += i
#
# print(f"Сумма чисел от 1 до {n} равна {total}")

# 13

# year = int(input("Введите год: "))
#
# a = year % 19
# b = year // 100
# c = year % 100
# d = b // 4
# e = b % 4
# f = (b + 8) // 25
# g = (b - f + 1) // 3
# h = (19 * a + b - d - g + 15) % 30
# i = c // 4
# k = c % 4
# l = (32 + 2 * e + 2 * i - h - k) % 7
# m = (a + 11 * h + 22 * l) // 451
#
# month = (h + l - 7 * m + 114) // 31
# day = ((h + l - 7 * m + 114) % 31) + 1
#
# print(f"Пасха в {year} году приходится на {day} число {month} месяца.")




