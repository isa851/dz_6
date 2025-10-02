numbers = set(range(1, 11))
print(numbers)

numbers.remove(5)
print(numbers)

numbers.add(20)
print(numbers)

second = {5, 10, 15, 20}

print(numbers & second)


print(numbers | second)


print(numbers - second)

def hello():
    print("Привет, мир!")
hello()


def line():
    print("-" * 20)
line()


def python_info():
    print("Python — это язык программирования. Он простой и удобный для начинающих.")
python_info()


def stars():
    print("*" * 10)
stars()


