from core.save_datas import save_product
from core.clear import clear
from datetime import datetime
from time import sleep
from core._register import open_register, close_register, calculate_cash_discrepacy, calculate_expected_balance, counted_cash
def cash_register(list, user):

    total = 0
    sale_id = 1
    last_ids = []
    shopping_cart = []
    expected_balance = []
    count_cash = []
    cash_withdraw = []
    products = ''

    opening_date = datetime.now().strftime('%d/%m/%y on %H:%M:%S')
    open_register(opening_date)

    payent_sales = {
        'Pix': [],
        'Cash': [],
        'Credit Card': [],
        'Debit': []
    }

    clear()
    while True:
        try:
            opening_balance = float(input('Opening balance: '))
            break
        except ValueError:
            print('Only numbers are accepted!')
            sleep(2)

    while True:
        print('[Y] Payment | [C] Close | [W] Withdrawls')
        product = input('Product: ').capitalize().strip()
        for datas in list:
            if datas['product'] == product:
                if datas['amount'] > 0:
                    datas['amount'] = datas['amount'] - 1
                    items = {
                        'product': datas['product'],
                        'price': datas['price']
                    }
                    shopping_cart.append(items)
                    total += datas['price']
                else:
                    print('This product has finished.')
                    sleep(2)
                    break
        clear()
        print('|' + '-' * 40 + '╮')
        print(f'| Product: ')
        for items in shopping_cart:
            print(f'| 1x {items['product']} - {items['price']} ')
        print('╰' + '─' * 40 + '╯ \n')
        print(f'| Total: {total} \n')

        if product == '0':
            clear()
            for items in shopping_cart:
                for datas in list:
                    if items['product'] == datas['product']:
                        datas['amount'] = datas['amount'] + 1
            shopping_cart.clear()
            total = 0
            products = ''
        
        elif product == 'Y':
            with open('sell_logs.txt', 'r', encoding='utf-8') as arquivo:
                lines = arquivo.readlines()
            for line in lines:
                if line.startswith('Sale_ID:'):
                    id = int(line.split(':')[1].strip().replace(';', ''))
                    last_ids.append(id)
            if last_ids:
                sale_id = last_ids[-1] + 1
            else:
                sale_id = 1

            payment_methods = ['Pix', 'Cash', 'Credit Card', 'Debit']
            print(' 1. Pix \n 2. Cash \n 3. Credit Card \n 4. Debit \n')
            while True:
                try:
                    payment = int(input('Payment method: '))
                    if payment in range(1,5):
                        payment_name = payment_methods[payment - 1]
                        break
                except ValueError:
                    print('Only numbers are accepted! \n ')
            if payment == 2:
                while True:
                    try:
                        money_received = float(input(' \nMoney recived: '))
                    except ValueError:
                        print('Please, use numbers only.')
                        sleep(2)
                        continue
                    if money_received < 0 or money_received < total:
                        print('Check the money recived.')
                        sleep(2)
                        continue
                    else:
                        change = money_received - total
                        print(f'Changes: {change} \n')
                        cash_received = money_received - change
                        break
            
            if payment == 2:
                count_cash.append(cash_received)

            payent_sales[payment_name].append(total)

                        

            print(' \n Purchase completed successfully! \n')

            date = datetime.now().strftime('%d/%m/%y')
            time = datetime.now().strftime('%H:%M:%S')

            expected_balance.append(total)


            save_product(list)
            with open("sell_logs.txt", 'a', encoding='utf-8') as arquivo:
                arquivo.write(f'Sale_ID: {sale_id:03d}; \n Date: {date}\n Time: {time} \n Products: \n {products} \n Payment: {payment_name} \n Total: {total:.2f} \n {'-' * 35} \n\n')

            sale_id += 1
            total = 0
            shopping_cart = []
            products = ''

        elif product == 'W':
            cash_withdrawals = float(input('Cash withdrawal: '))
            cash_withdraw.append(cash_withdrawals)

        elif product == 'C':
            confirm = input('Are you sure you want to exit?: ').lower().strip()
            if confirm == 'y':

                closing_date = datetime.now().strftime('%d/%m/%y on %H:%M:%S')
                date = close_register(closing_date)
                expected = calculate_expected_balance(expected_balance, opening_balance, cash_withdraw)
                discrepancy = calculate_cash_discrepacy(sum(count_cash), sum(expected_balance))
                payments = ''
                for method, values in payent_sales.items():
                    total = sum(values)
                    payments += (f'{method}: {total} \n')

                with open('cash_register_closing.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write('========== CASH REGISTER CLOSING ========== \n' 
                    'REGISTER INFORMATION \n'
                    f'Opening date: {opening_date} \n'
                    f'Closing date: {date} \n'
                    f'Cashier: {user} \n'
                    'PAYMENT SUMMARY \n'
                    f'{payments} \n'
                    'CASH RECONCILIATION \n'
                    f'Opening balance: {opening_balance} \n'
                    f'Cash withdrawals: {sum(cash_withdraw)} \n'
                    f'Expected balance: {expected} \n'
                    f'Disrepancy: {discrepancy} \n'
                    f'{'=' * 35} \n \n')
                break
            elif confirm == 'n':
                continue