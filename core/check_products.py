from time import sleep
def check_products(list):
    for datas in list:
        if datas['amount'] <= 5:
            print('|' + '-' * 40 + '╮')
            print(f'| Product: {datas['product']}')
            print(f'| Quantity: {datas['amount']}')
            print('╰' + '─' * 40 + '╯')
            sleep(0.5)