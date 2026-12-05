def load_product(list):
    with open('products.txt', 'r', encoding='utf-8') as arquivo:
        for lines in arquivo:
            items = lines.strip().split('; ')
            datas = {
                'product': items[0],
                'price': float(items[1]),
                'amount': int(items[2]),
                'date': items[3]
            }
            list.append(datas)