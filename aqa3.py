#x = 10
#if x > 1:
#    print('x more then 11')
#else:
#    print('x less than 11')


#score = 80
#if score >= 90:
#    print("Excellent!")
#elif score >= 60:
#    print("Good!")
#else:
#    print("Be better")

users = ["Алиса", "Боб", "Джейн"]
for i in users:
    print(f"Привет, {i}")


counter = 0
while counter < 3:
    print (f"Счетчик: {counter}")
    counter = counter + 1

def my_cat(name="Pushok", age=1):
    print(f"I have a cat, {name}, he {age} years old")
print(my_cat())

#print(my_cat("Barsik", 3))\

age = 20
assert age >= 18, "Возраст должент быть не менее 18 лет"
print("Проверка пройдена!")