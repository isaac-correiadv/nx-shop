from time import sleep
def search_products(list):
    product = input('Type the product you\'re looking for: ').capitalize().strip()
    for datas in list:
        if datas['product'] == product:
            print('|' + '-' * 40 + '╮')
            print(f'| Product: {datas['product']}')
            print(f'| Price: {datas['price']}')
            print(f'| Quantity: {datas['amount']}')
            print(f'| Last update: {datas['date']}')
            print('╰' + '─' * 40 + '╯')
            sleep(2)