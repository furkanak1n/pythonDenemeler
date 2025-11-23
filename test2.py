import bcrypt

def hash_password(password):
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    return hashed_password

def check_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed)

if __name__ == "__main__":
    password_to_hash = "my_secure_password"

    hashed = hash_password(password_to_hash)
    print(f"Original Password: {password_to_hash}")
    print(f"Hashed Password: {hashed}")

    input_password = "my_secure_password"
    if check_password(input_password, hashed):
        print("Password match!")
    else:
        print("Password does not match.")