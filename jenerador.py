import random

simbolos = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
a = int(input("Lonjitud: "))
nueva = ""
for i in range(a):
    nueva = nueva + random.choice(simbolos)
print(nueva)
