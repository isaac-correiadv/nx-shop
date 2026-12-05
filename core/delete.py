from time import sleep
def delete_product(list):
    remove_product = input('Name of the product to be removed: ').capitalize().strip()
    for datas in list:
        if datas['product'] == remove_product:
            list.remove(datas)
            break