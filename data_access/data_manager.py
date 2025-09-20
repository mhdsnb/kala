import sqlite3


def save_kala(id, title, brand, price, exp):
    connection = sqlite3.connect("kala_db.db")
    cursor = connection.cursor()
    cursor.execute("insert into kala(id,title,brand,price,exp) values(?,?,?,?,?)",
                       [id.get(), title.get(), brand.get(), price.get(),exp.get()])
    connection.commit(),
    connection.close()