def open_register(opening_date):
    return opening_date

def close_register(closing_date):
    return closing_date

def calculate_expected_balance(payment, opening_balance, cash_withdrawals):
    expected_balance = sum(payment) + opening_balance - sum(cash_withdrawals)
    return expected_balance

def counted_cash(cash):
    counted_cash = sum(cash)
    return counted_cash

def calculate_cash_discrepacy(counted_cash, expected_balance):
    return counted_cash - expected_balance

def best_seller():
    with open('best_seller.txt', 'r', encoding='utf-8') as arquivo:
        products = arquivo.readlines()

        count_product = {}

        for product in products:
            product = product.strip()

            if product in count_product:
                count_product[product] += 1
            else:
                count_product[product] = 1
        for item, quantity in count_product.items():
            print(f'{item} - {quantity}x')
        print('-' * 15)