# text = "hello mr hex!!"

# data = text.encode("utf-8")

# print(data)

# # working :

# input_user = str(input("enter your text: "))

# mr_hex = []

# for item in input_user:
#     mr_hex.append(item.encode("utf-8").hex())

# print(mr_hex)

# another


def convert_hex(input_user2):
    final_output = input_user2.encode("utf-8").hex()
    return final_output


result = convert_hex(input("enter your text: "))
print(result)
