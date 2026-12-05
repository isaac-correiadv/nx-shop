users_datas = []

def load_users():
    with open('users.txt', 'r', encoding='utf-8') as arquivo:
        for users in arquivo:
            separate = users.strip().split('; ')
            datas = {
                'user': separate[0],
                'password': separate[1]
            }
            users_datas.append(datas)
            print(users_datas)

def login():
    while True:
        user = input('User: ')
        password = input('Password: ')
        for datas in users_datas:
            if user == datas['user'] and password == datas['password']:
                return user