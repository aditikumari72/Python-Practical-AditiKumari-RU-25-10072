# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 2
# Question Number: 2.1
# Program: Retail billing helper

def totals(subtotal):
    rate = .10 if subtotal >= 1000 else .05 if subtotal >= 500 else 0
    discount = subtotal*rate
    gst = (subtotal-discount)*.05
    return discount,gst,subtotal-discount+gst
