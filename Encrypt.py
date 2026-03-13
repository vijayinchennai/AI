import bcrypt

import bcrypt

password = b"mysecretpassetetetretrewgsgafdgfdfgdssdfssssdfgsgdgdgdgdfdfdfdword"
# Generate salt + hash
hashed = bcrypt.hashpw(password, bcrypt.gensalt())
print(hashed)

# Verify password
if bcrypt.checkpw(b"mysecretpassetetetretrewgsgafdgfdfgdssdfssssdfgsgdgdgdgdfdfdfdword", hashed):
    print("Password matches!")
else:
    print("Password does not match!")
