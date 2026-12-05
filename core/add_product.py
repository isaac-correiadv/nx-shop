from datetime import datetime
from time import sleep
def add_product(list):
    product_name = input('Add product: ').capitalize().strip()
    if not product_name:
        print('Product name cannot be empty!')
        sleep(3)
        return
    try:
        product_price = float(input('Price: '))
        quantity = int(input('Quantity: '))
    except ValueError:
            print('-'*20)
            print('Invalid input!')
            print('Please enter a valid product name and a numeric price.')
            print('-'*20)
            sleep(3)
            return
    if product_price < 0:
        print('Price cannot be negative!')
        sleep(3)
        return
    if quantity < 0:
         print('Amount cannot be negative!')
         sleep(3)
    current_date = datetime.now().strftime('%d/%m/%y ás %H:%M:%S')
    datas = {
        'product': product_name,
        'price': product_price,
        'amount': quantity,
        'date': current_date
    }
    list.append(datas)

    print('The product has been successfully added!')
    print('-'*20)