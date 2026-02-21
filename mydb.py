import mysql.connector

dataBase = mysql.connector.connect(
    host="localhost",
    user="didier",
    password="DidierJr.#007",
)

cursor = dataBase.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS testdb")

print("Database created successfully")