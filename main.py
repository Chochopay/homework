import sqlite3
from datetime import datetime


conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

conn.commit()


def add_user():
    name = input("Введите имя пользователя: ")
    cursor.execute("INSERT INTO users (username) VALUES (?)", (name,))
    conn.commit()
    print("Пользователь добавлен.")


def add_post():
    user_id = input("Введите user_id: ")
    title = input("Введите заголовок поста: ")
    content = input("Введите текст поста: ")
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO posts (user_id, title, content, created_at)
    VALUES (?, ?, ?, ?)
    """, (user_id, title, content, created_at))

    conn.commit()
    print("Пост добавлен.")


def show_users():
    cursor.execute("SELECT * FROM users")
    for row in cursor.fetchall():
        print(row)


def show_posts():
    cursor.execute("SELECT * FROM posts")
    for row in cursor.fetchall():
        print(row)


def menu():
    while True:
        print("1. Добавить пользователя")
        print("2. Добавить пост")
        print("3. Показать пользователей")
        print("4. Показать посты")
        print("5. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            add_user()
        elif choice == "2":
            add_post()
        elif choice == "3":
            show_users()
        elif choice == "4":
            show_posts()
        elif choice == "5":
            break
        else:
            print("Ты что-то странное ввел, попробуй снова.")


menu()
conn.close()