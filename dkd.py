
# # print("hello ")
# # print("это моя первая программа.")

# # name = input("как тебя зовут ")
# # print("приятно познакомиться,", name)

# #3 task
# number1= int(input("Введите число: ")) 
# if number1 % 2 == 0:
#     print("Число четное.")
# else:
#     print("Число нечетное.")

# #1 task
# number = int(input("Введите число: "))
# if number > 0:
#     print("Число положительное.")
# elif number < 0:
#     print("Число отрицательное.")
# else:
#     print("Число равно нулю.")

# #2 task
# age= int(input("Скажите ваш возраст: "))
# if age < 18:
#     print ("Доступ закрыт.")
# else:
#     print ("Добро пожаловать")



# #4 task
# a = int(input("Введите первое число: "))
# b = int(input("Введите второе число: "))
# if a > b:
#     print("Первое число больше второго.")
# elif a < b:
#     print("Второе число больше первого.")
# else:
#     print("Числа равны.")   

# #5 task
# month = int(input("Введите номер месяца (1-12): "))
# if month == 12 or month == 1 or month == 2:
#     print("Зима")
# elif month == 3 or month == 4 or month == 5:
#     print("Весна")
# elif month == 6 or month == 7 or month == 8:
#     print("Лето")
# elif month == 9 or month == 10 or month == 11:
#     print("Осень")
# else:
#     print("Некорректный номер месяца.")

# #6 task
# score = int(input("Введите количество баллов (0-100): "))
# if score >= 90:
#     print("Оценка: 5")
# elif score >= 75:
#     print("Оценка: 4")
# elif score >= 60:
#     print("Оценка: 3")
# else:
#     print("Оценка: 2")

# #7 task
# year = int(input("Введите год: "))  
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print("Год високосный.")
# else:
#     print("Год не високосный.")

# #8 task
# a = int(input("Введите первую сторону: "))
# b = int(input("Введите вторую сторону: "))
# c = int(input("Введите третью сторону: "))  
# if a == b == c:
#     print("Это равносторонний треугольник.")
# elif a == b or b == c or a == c:
#     print("Это равнобедренный треугольник.")
# else:
#     print("Это разносторонний треугольник.")     


# #9 task
# password = input("Введите пароль: ")
# if len(password) < 8:
#     print("Пароль слишком короткий. Он должен содержать не менее 8 символов.")
# elif password == "password":
#     print("Пароль не должен совпадать со словом 'password'.")
# else:
#     print("Пароль принят.")

#     #10.1 task
# a = float(input("Введите первое число: "))
# b = float(input("Введите второе число: "))
# operation = input("Введите операцию (+, -, *, /): ")    
# if operation == "+":
#     result = a + b
#     print("Результат:", result)
# elif operation == "-":
#     result = a - b
#     print("Результат:", result)
# elif operation == "*":
#     result = a * b
#     print("Результат:", result)
# elif operation == "/":
#     if b != 0:
#         result = a / b
#         print("Результат:", result)
#     else:
#         print("Ошибка: деление на ноль.")
# else:
#     print("Ошибка: неизвестная операция.")  

#     #10.2 task
# c = float(input("Введите первое число: "))
# d = float(input("Введите второе число: "))
# operation = input("Введите операцию (+, -, *, /): ")

# match operation:
#     case "+":
#         result = c + d
#         print("Результат:", result)
#     case "-":
#         result = c - d
#         print("Результат:", result)
#     case "*":
#         result = c * d
#         print("Результат:", result)
#     case "/":
#         if d != 0:
#             result = c / d
#             print("Результат:", result)
#         else:
#             print("Ошибка: деление на ноль.")
#     case _:
#         print("Ошибка: неизвестная операция.")  


# # #1 task
# for i in range(1, 11):
#     print(i )


# # #2 task
# N = int(input("Введите число N: "))
# for i in range(1, N + 1): 
#   print("result:", i) 

#   #3 task
#   number4 = int(input("Введите число: "))
#   for i in range(1, 11):
#    print(f"{number4} x {i} = {number4 * i}")

#  # 4 task
# for a in range(50, 0, -2):
#     print(a, end=" ")

# # #5 task
# number7 = int(input("Введите число: "))
# count = 0

# while number > 0:
#     number = number // 10
#     count += 1

# print("Количество цифр:", count)

# #6 task

# import random

# secret = random.randint(1, 100)
# attempts = 0

# while True:
#     guess = int(input("Угадай число от 1 до 100: "))
#     attempts += 1

#     if guess == secret:
#         print("Правильно! Ты угадала!")
#         break
#     elif guess < secret:
#         print("Больше")
#     else:
#         print("Меньше")

# print("Количество попыток:", attempts)


# #7 task 
# n = int(input("Введите высоту треугольника: "))

# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     print()


# #8 task

# for n in range(2, 101):
#     for i in range(2, n):
#         if n % i == 0:
#             break
#     else:
#         print(n, end=" ")


# #9 task

# n = int(input("Сколько чисел вывести? "))

# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# #1 task
# def rectangle_area(a, b):
#     return a * b    
# print(rectangle_area(5, 3))

# #2 task
# def price_with_discount(price, discount=10):
#     discounted_price = price * (1 - discount / 100)
#     return discounted_price
# print(price_with_discount(1000))  # Использует стандартную скидку 10%
# print(price_with_discount(1000, 25))  # Использует скидку 25%    

# #3 task
# def total_cost(price, quantity):
#     return price * quantity

# total = total_cost(250, 3) + total_cost(400, 2)
# print(total)  # 1550  


def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            print("Число найдено на позиции", mid)
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    print("Такого числа нет")
    return -1                         


numbers = [3, 8, 12, 17, 23, 31, 42, 56]
print(binary_search(numbers, 31))     # (выведет 5)
print(binary_search(numbers, 10))     # (выведет -1)





from datetime import date


class Book:
    library = "Центральная библиотека"           

    def __init__(self, title, author, year):      
        self.title = title                       
        self.author = author                      
        self.year = year                          

    def info(self):                               
        print(f"Название: {self.title}, автор: {self.author}, год: {self.year}")

    def age(self):                               
        return date.today().year - self.year

    def is_old(self):                             
        return self.age() > 50


# Часть 1 
b1 = Book("Преступление и наказание", "Достоевский", 1866)  
b2 = Book("1984", "Оруэлл", 1949)
b3 = Book("Гарри Поттер тайная комната", "Роулинг", 1997)

print(b1.title, b1.author, b1.year)
print(b2.title, b2.author, b2.year)
print(b3.title, b3.author, b3.year)

#Часть 2
b2.year = 1950                                   
print(b2.year)

b1.pages = 672                                    
print(b1.pages)

print(Book.library)                               
print(b1.library)

#Часть 3
for b in (b1, b2, b3):                            
    b.info()
    print("Возраст:", b.age())
    print("Старая:", b.is_old())