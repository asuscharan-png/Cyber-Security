import base64

msg = input("enter message :")

enc = base64.b64encode(msg.encode())
print("Encode :",enc.decode())

dec = base64.b64decode(enc).decode()
print("Decode:",dec)