from core.clear import clear
from time import sleep
from datetime import datetime
def update_product(list):
    field = input('Field of update: ').lower().strip()
    if field == 'product':
        previous_item = input('Product to be updated: ').capitalize().strip()
        new_product = input('New product: ').capitalize().strip()
        for datas in list:
            if datas['product'] == previous_item:
                datas['product'] = new_product.capitalize().strip()
                datas['date'] = datetime.now().strftime('%d/%m/%y on %H:%M:%S')
                print(f'{datas['product']}')
                break

    elif field == 'price':
        product = input('Type the product\'s price you want to update: ')
        previous_price = float(input('Previous price: '))
        new_price = float(input('New price: '))
        for datas in list:
            if datas['product'] == product and datas['price'] == previous_price:
                datas['price'] = new_price
                datas['date'] = datetime.now().strftime('%m/%y/%d on %H:%M:%S')
                clear()
                print('Price was successfully updated!')
                sleep(0.5)
                break
