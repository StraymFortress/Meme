import random
symbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
count = int(input("Выберите кол-во чисел для генерации пароля"))
result = ""
for i in range(count):
    rand_char = random.choice(symbols)
    result += rand_char
print("Ваш сгенерированный пароль", result)
