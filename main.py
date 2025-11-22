import sqlite3


conn = sqlite3.connect("AnimalKingdom.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS Animals (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    AnimalName TEXT,
    AnimalType TEXT
)
""")


cursor.execute("DELETE FROM Animals")

cursor.executemany("""
INSERT INTO Animals (AnimalName, AnimalType)
VALUES (?, ?)
""", [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець")
])


cursor.execute("""
UPDATE Animals
SET AnimalName = 'Сокіл'
WHERE AnimalName = 'Орел'
""")


print("Ссавці:")
cursor.execute("SELECT * FROM Animals WHERE AnimalType = 'Ссавець'")
for row in cursor.fetchall():
    print(row)


print("\nВсі тварини:")
cursor.execute("SELECT * FROM Animals")
for row in cursor.fetchall():
    print(row)


conn.commit()
conn.close()
