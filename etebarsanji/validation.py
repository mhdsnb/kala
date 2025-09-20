import re

#id
def validate_id(id):
    if re.match('^[0-9]$', id):
        return id
    else:
        raise ValueError (" Invalid id ")
#title
def validate_title(title):
    if re.match(r"^[a-zA-Z\s]{3,30}$", title):
        return title
    else:
        raise ValueError (" Invalid title !!! ")

#brand
def validate_brand(brand):
    if re.match(r"^[a-zA-Z\s]{4,25}$", brand):
        return brand
    else:
        raise ValueError (" Invalid brand !!! ")

#price
def validate_price(price):
    if re.match(r"^[0-9]+$", price):
        return price
    else:
        raise ValueError (" Invalid price !!! ")