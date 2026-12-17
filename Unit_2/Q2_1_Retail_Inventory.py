# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 2
# Question Number: 2.1
# Program: Modular Retail Inventory & Billing System

import math
from datetime import datetime
from billing_utils import totals
inventory = {'A':{'name':'Rice','price':80,'stock':20,'category':'Grocery'},'B':{'name':'Juice','price':40,'stock':30,'category':'Beverage'},'C':{'name':'Notebook','price':60,'stock':15,'category':'Stationery'}}
cart=[]; promo={'Grocery','Beverage'}
while True:
    for code,item in inventory.items(): print(code,item)
    code=input('Product code or done: ').upper()
    if code=='DONE': break
    if code not in inventory: print('Unknown code'); continue
    try: qty=int(input('Quantity: '))
    except ValueError: print('Invalid quantity'); continue
    item=inventory[code]
    if not 0<qty<=item['stock']: print('Insufficient stock or invalid quantity'); continue
    item['stock']-=qty; cart.append((code,qty))
print('INVOICE',datetime.now().isoformat(timespec='seconds'))
for code,qty in cart: print(inventory[code]['name'],qty,inventory[code]['price']*qty)
subtotal=math.fsum(inventory[c]['price']*q for c,q in cart)
categories={inventory[c]['category'] for c,q in cart}
print('Categories:',sorted(categories),'Promotional:',sorted(categories & promo),'Non-promotional:',sorted(categories-promo))
d,g,total=totals(subtotal)
print(f'Subtotal {subtotal:.2f} | Discount {d:.2f} | GST {g:.2f} | Total {total:.2f}')
