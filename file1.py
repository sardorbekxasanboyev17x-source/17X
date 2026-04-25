# a=input('salom')
# print(a)
#
# def qiymat(**kwargs):
#     result =[]
#     for  value in kwargs.values():
#         if isinstance(value,(int, float)):
#             result.append(value)
#     return result
# print(qiymat(ism='sardor', age=19, id=40 ))



# def qiymatlar(**kwargs):
#     xso = []
#
#     for key, value in kwargs.items():
#         print(f"key: {key}, value: {value}")
#         xso.append(value)
#
#     return xso
#
# natija = qiymatlar(name="sardor", age=20, id=40)
#
# print("Qaytgan ro'yxat:", natija)
#
# def kopaytirish(*args, **kwargs):
#     kopaytir = kwargs.get("kopaytir", 1)
#     natija = []
#     for son in args:
#         natija.append(son * kopaytir)
#     return natija
# natija = kopaytirish(2, 3, 4, kopaytir=5)
# print(natija)



#
# def sonlar(*args, **kwargs):
#     toq = []
#     juft=[]
#     a = list(kwargs.values())[0]
#
#     for i in args:
#
#         if i % 2 == 0:
#             juft.append(i)
#         elif i%2==1:
#             toq.append(i)
#     if a==True:
#         return juft
#     elif a==False:
#         return toq
#
# print(sonlar(1, 2, 3, 4, 5, 6, kwargs=True))


#
# with open("sardor_txt", 'w') as file:
#     file.write("salom sardor")
# with open("sardor_txt", 'a') as file:
#     print(file.write('salom sardor'))

#
# with open("sardor_txt", 'a') as file:
#     file.write("salom sardor")
# with open("sardor_txt", 'r') as file:
#     print(file.read())

#
# import csv
# with open("jaloliddin.csv", 'w', newline='') as file:
#     writer=csv.writer(file)
#     writer.writerow(["name", "age", "id"])
#     writer.writerow(["Gulyuz", "21", "1"])
#     writer.writerow(["Yaxyo", "19", "2"])
#     writer.writerow(["Sardor", "20", "3"])


#
#
# with open("sardor_txt", 'r') as file:
#     a=file.read()
#     b=0
#     for i in a:
#         if i=='a':
#             b+=1
# print (b)
#
# class Animal:
#     def __init__(self , name, age):
#         self.name=name
#         self.age=age
#     def sound(self):
#         print("Animallarni ovozi")
#
# class Cat(Animal):
#     def sound(self):
#         print(f"{self.name} Miyov Miyov deb {self.age}ga kirganini aytmoqchi boldi")
#
# class Dog(Animal):
#     def sound(self):
#         print(f"{self.name} Wow Wow deb {self.age}ga kirganini aytmoiqchi boldi")
#
# a=Cat("Mosh", 2)
# a.sound()
# b=Dog("Olabay", 5)
# b.sound()


# class Student:
#     def __init__(self, name):
#         self.name = name
#
# a=Student("Sardor")
# print(a.name)


# class Car:
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year
#
# car1 = Car("BMW", 2020)
# print(car1.brand, car1.year)


#
# with open("file.txt", "r") as f:
#     text = f.read()
#     count = text.count("a")
#     print(count)

#
# text = input("Matn kiriting: ")
# word = input("So'z kiriting: ")
#
# length = len(text)
#
# index = text.find(word)
#
#
# first_5 = text[:5]
# last_5 = text[-5:]
#
# upper_text = text.upper()
# lower_text = text.lower()
#
# print("\nHisobot:")
# print("Uzunlik:", length)
# print("So'z indeksi:", index)
# print("Birinchi 5:", first_5)
# print("Oxirgi 5:", last_5)
# print("UPPER:", upper_text)
# print("past:", lower_text)


# Normativ 2


# email = input("Email kiriting: ")
#
#
# at_index = email.find("@")
#
#
# if at_index != -1:
#
#     after_at = email[at_index + 1:]
#
#
#     dot_index = after_at.find(".")
#
#     if dot_index != -1 and len(after_at) > dot_index + 1:
#         print("\nHisobot:")
#         print("Email to'g'ri")
#     else:
#         print("\nHisobot:")
#         print("Email noto'g'ri")
# else:
#
#
#     print("\nHisobot:")
#     print("Email noto'g'ri")

#
# try:
#     user=int(input("Son kirit "))
#
#     if user%2==0:
#         print (user**2, 'kvadratini chiqar')
#     else:
#         print(user**3, 'Kubini chiqar')
# except:
#     print("Son kiriting ")


# a=[1, '2', 3, 'salom', 4.5 ]
# s=0
# for i in a:
#     if type(i)==int or type(i)==float:
#         s+=i
# print(s)
#
# text = input("Matn: ")
#
# harf = 0
# raqam = 0
#
# for c in text:
#     if c >= 'a' and c <= 'z' or c >= 'A' and c <= 'Z':
#         harf += 1
#     if c >= '0' and c <= '9':
#         raqam += 1
#
# print("Harflar:", harf)
# print("Raqamlar:", raqam)

# total = 0
# count = 0
#
# while True:
#     n = int(input("Son kirit : "))
#
#     if n == 0:
#         break
#
#     total += n
#     count += 1
#
# if count > 0:
#     print("O‘rtacha:", total / count)
# else:
#     print("Hech qanday son kiritilmadi")

#
# a = [1, 3, 5, 7]
#
# juft = []
#
# for i in a:
#     if i % 2 == 0:
#         juft.append(i)
#
# if juft:
#     print(juft)
# else:
#     print("topilmadi")


# a = int(input("Son kirit: "))
# b = int(input("Son kirit: "))
#
# if b == 0:
#     print("Xato: 0 ga bo‘lish mumkin emas")
# else:
#     print("Natija:", a / b)


# lst = [10, "10", 5.5, False, "hi", 20]
# res = []
#
# for i in lst:
#     if isinstance(i, bool):
#         res.append("boolean")
#     elif isinstance(i, (int, float)):
#         res.append("number")
#     elif isinstance(i, str):
#         res.append("text")
#
# print(res)


# for i in range(1, 101):
#     if i % 15 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)


# lst = [3, 7, 2, 9, 5]
#
# max_son = lst[0]
# for i in lst:
#     if i > max_son:
#         max_son = i
#
# print(max_son)


# d = {"a": 1, "b": 4, "c": 7, "d": 2}
#
# for k, v in d.items():
#     if v % 2 == 0:
#         print(k, v)


# a=input("Matn kirit: ")
# harf=0
# raqam=0
# for i in a:
#     if i>="a" and i<="e" or i>="A" and i<="E":
#         harf+=1
#     if i>="3" and i<="4":
#         raqam+=1
# print("Harflar:" , harf)
# print("Raqam:", raqam)

# total = 0
# count = 0
#
# while True:
#     n = int(input("Son kirit : "))
#
#     if n == 0:
#         break
#
#     total += n
#     count += 1
#
# if count > 0:
#     print("O‘rtacha:", total / count)
# else:
#     print("Hech qanday son kiritilmadi")


# a=[ 1, 3, 5, 7]
# juft=[]
# for i in a:
#     if i%2==0:
#         juft.append(i)
# if juft:
#     print(juft)
# else:
#     print("Topilmadi")

# lst = [3, 7, 2, 9, 5]
#
# max_son = lst[0]
# for i in lst:
#     if i > max_son:
#         max_son = i
#
# print(max_son)






