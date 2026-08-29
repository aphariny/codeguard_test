import sqlite3
import os

USERNAME = "admin"
PASSWORD = "admin123"

def login():
    username = input("Username: ")
    password = input("Password: ")

    if username == USERNAME and password == PASSWORD:
        print("Login successful")
    else:
        print("Invalid credentials")


def search_user(username):
    connection = sqlite3.connect("users.db")

    query = "SELECT * FROM users WHERE username = '" + username + "'"

    result = connection.execute(query)

    return result.fetchall()


def run_command(command):
    os.system("ping " + command)


login()
