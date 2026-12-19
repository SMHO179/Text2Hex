text = "hello mr hex!!"

data = text.encode("utf-8")

print(data)

# working :

input_user = str(input("enter your text: "))

mr_hex = []

for item in input_user:
    mr_hex.append(item.encode("utf-8").hex())

print(mr_hex)
