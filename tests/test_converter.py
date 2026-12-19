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


from typing_extensions import final


def convert_hex(input_user2):
    HEX_output = input_user2.encode("utf-8").hex()
    return HEX_output


result = convert_hex(input("enter your text: "))
print(result)


def convert_text(input_user1):
    TEXT_output = bytes.fromhex(input_user1)
    return TEXT_output.decode("utf-8")
    
result1 = convert_text(input("enter your text: "))
print(result1)
