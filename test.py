import hashlib
x = hashlib.md5('justformyfacebook'.encode("utf-8")).hexdigest()
print(x)
import hashlib
y = hashlib.sha256('justformyfacebook'.encode("utf-8")).hexdigest()
print(y)
print(x)
print(y)