def save_product(list):
    with open('products.txt', 'w', encoding='utf-8') as arquivo:
        for datas in list:
            arquivo.write(f'{datas['product']}; {datas['price']}; {datas['amount']}; {datas['date']} \n')