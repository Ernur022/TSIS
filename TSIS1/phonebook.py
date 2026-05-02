from connect import connect
import json
import csv


def add_contact():
    conn = connect()
    cur = conn.cursor()

    name = input("Имя: ")
    email = input("Email: ")
    birthday = input("YYYY-MM-DD: ")

    cur.execute(
        "INSERT INTO contacts(name,email,birthday) VALUES (%s,%s,%s)",
        (name, email, birthday)
    )

    conn.commit()
    cur.close()
    conn.close()


def add_phone():
    conn = connect()
    cur = conn.cursor()

    name = input("Имя: ")
    phone = input("Телефон: ")
    type_ = input("Тип (home/work/mobile): ")

    cur.execute("CALL add_phone(%s,%s,%s)", (name, phone, type_))

    conn.commit()
    cur.close()
    conn.close()


def move_group():
    conn = connect()
    cur = conn.cursor()

    name = input("Имя: ")
    group = input("Группа: ")

    cur.execute("CALL move_to_group(%s,%s)", (name, group))

    conn.commit()
    cur.close()
    conn.close()


def search():
    conn = connect()
    cur = conn.cursor()

    q = input("Поиск: ")

    cur.execute("SELECT * FROM search_contacts(%s)", (q,))
    for row in cur.fetchall():
        print(row)

    cur.close()
    conn.close()


def filter_group():
    conn = connect()
    cur = conn.cursor()

    group = input("Группа: ")

    cur.execute("""
        SELECT c.name, p.phone
        FROM contacts c
        JOIN groups g ON c.group_id = g.id
        LEFT JOIN phones p ON c.id = p.contact_id
        WHERE g.name = %s
    """, (group,))

    for row in cur.fetchall():
        print(row)

    cur.close()
    conn.close()


def pagination():
    conn = connect()
    cur = conn.cursor()

    page = 0
    limit = 3
    sort = input("Сортировка (name/birthday/created_at): ")

    while True:
        cur.execute("SELECT * FROM get_contacts(%s,%s,%s)", (limit, page*limit, sort))
        rows = cur.fetchall()

        for r in rows:
            print(r)

        cmd = input("next / prev / quit: ")

        if cmd == "next":
            page += 1
        elif cmd == "prev" and page > 0:
            page -= 1
        else:
            break

    cur.close()
    conn.close()


def export_json():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.name, c.email, p.phone
        FROM contacts c
        LEFT JOIN phones p ON c.id = p.contact_id
    """)

    data = cur.fetchall()

    with open("contacts.json", "w") as f:
        json.dump(data, f, indent=4)

    cur.close()
    conn.close()


def import_json():
    conn = connect()
    cur = conn.cursor()

    with open("contacts.json") as f:
        data = json.load(f)

    for name, email, phone in data:
        cur.execute("SELECT id FROM contacts WHERE name=%s", (name,))
        exists = cur.fetchone()

        if exists:
            ans = input(f"{name} есть. overwrite? y/n: ")
            if ans == 'y':
                cur.execute("DELETE FROM contacts WHERE name=%s", (name,))
            else:
                continue

        cur.execute("INSERT INTO contacts(name,email) VALUES (%s,%s)", (name, email))

    conn.commit()
    cur.close()
    conn.close()


def import_csv():
    conn = connect()
    cur = conn.cursor()

    with open("contacts.csv") as f:
        reader = csv.DictReader(f)

        for row in reader:
            cur.execute(
                "INSERT INTO contacts(name,email,birthday) VALUES (%s,%s,%s)",
                (row['name'], row['email'], row['birthday'])
            )

    conn.commit()
    cur.close()
    conn.close()


# МЕНЮ
while True:
    print("\n1. Добавить контакт")
    print("2. Добавить телефон")
    print("3. Поиск")
    print("4. Фильтр по группе")
    print("5. Экспорт JSON")
    print("6. Импорт JSON")
    print("7. Переместить в группу")
    print("8. Пагинация")
    print("9. Импорт CSV")
    print("0. Выход")

    choice = input(">> ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        add_phone()
    elif choice == "3":
        search()
    elif choice == "4":
        filter_group()
    elif choice == "5":
        export_json()
    elif choice == "6":
        import_json()
    elif choice == "7":
        move_group()
    elif choice == "8":
        pagination()
    elif choice == "9":
        import_csv()
    elif choice == "0":
        break