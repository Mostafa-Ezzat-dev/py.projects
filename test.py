import hashlib
x = hashlib.md5('justformyfacebook'.encode("utf-8")).hexdigest()
print(x)