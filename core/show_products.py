from time import sleep
def show_product(list):
    for datas in list:
        print('|' + '-' * 40 + '╮')
        print(f'| Product: {datas['product']}')
        print(f'| Price: {datas['price']}')
        print(f'| Quantity: {datas['amount']}')
        print(f'| Last update: {datas['date']}')
        print('╰' + '─' * 40 + '╯')
        sleep(0.5)