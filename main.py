from time import sleep
import os
from core.clear import clear
from core.add_product import add_product
from core.save_datas import save_product
from core.show_products import show_product
from core.load_products import load_product
from core.update_product import update_product
from core.delete import delete_product
from core.search_product import search_products
from core.cash_register import cash_register
from core.check_products import check_products
from login import load_users, login
from core._register import best_seller
os.system('clear')

title = 'NX\'S SHOP'
print(title.center(50))

products = []



if os.path.exists('products.txt'):
    load_product(products)
    load_users()

user = login()

while True:
    if user == 'admin':
        print(' 1. Add \n 2. Read \n 3. Update \n 4. Delete \n 5. Search \n 6. Cash Register \n 7. Check Products \n 8. Exit ')
        try:
            opt = int(input('Type your option: '))
        except ValueError:
            print('-'*20)
            print('Invalid option!')
            print('Try a number between [1 - 8]')
            print('-'*20)
            sleep(3)
            continue
        print('-'*20)

        if opt == 1:
            add_product(products)
            save_product(products)

        elif opt == 2:
            show_product(products)
        

        elif opt == 3:
            update_product(products)
            save_product(products)


        elif opt == 4:
            delete_product(products)
            save_product(products)

        elif opt == 5:
            search_products(products)

        elif opt == 6:
            cash_register(products, user)

        elif opt == 7:
            check_products(products)

        elif opt == 8:
            clear()
            print('See you!')
            sleep(3)
            clear()
            break 
        elif opt == 9:
            best_seller()

            
    elif user == 'cashier1':
        cash_register(products, user)
        break
    print('Loading...')
    print('-'*20)
    sleep(1.5)