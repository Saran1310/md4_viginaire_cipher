message ="lapin"
key= 3 
crypted_message=""
for char in message:
    crypted_char= chr((ord(char)+key) % 1114112)
    crypted_message += crypted_char
print(crypted_message)