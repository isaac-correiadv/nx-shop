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

