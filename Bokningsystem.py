import sqlite3

# Skapar databas och tabell
def skapa_databas():
    try:
        conn = sqlite3.connect("bokningar.db")
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS bokningar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            namn TEXT,
            datum TEXT,
            plats TEXT
        )
        """)

        conn.commit()
        conn.close()

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


# Lägg till bokning
def lagg_till_bokning():
    try:
        namn = input("Namn: ")
        datum = input("Datum: ")
        plats = input("Plats: ")

        conn = sqlite3.connect("bokningar.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO bokningar (namn, datum, plats) VALUES (?, ?, ?)",
            (namn, datum, plats)
        )

        conn.commit()
        conn.close()

        print("Bokning sparad!")

    except ValueError:
        print("Fel.")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


# Visa alla bokningar
def visa_bokningar():
    try:
        conn = sqlite3.connect("bokningar.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM bokningar")

        bokningar = cursor.fetchall()

        for bokning in bokningar:
            print(bokning)

        conn.close()

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


# Ta bort bokning
def ta_bort_bokning():
    try:
        id_nummer = int(input("Ange bokningens ID: "))

        conn = sqlite3.connect("bokningar.db")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM bokningar WHERE id = ?",
            (id_nummer,)
        )

        conn.commit()
        conn.close()

        print("Bokning borttagen!")

    except ValueError:
        print("Du måste ange ett nummer.")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


# Huvudmeny
def meny():
    skapa_databas()

    while True:

        print("Bokningssystem")
        print("1. Lägg till bokning")
        print("2. Visa bokningar")
        print("3. Ta bort bokning")
        print("4. Avsluta")

        val = input("Välj: ")

        if val == "1":
            lagg_till_bokning()

        elif val == "2":
            visa_bokningar()

        elif val == "3":
            ta_bort_bokning()

        elif val == "4":
            print("Programmet avslutas.")
            break

        else:
            print("Ogiltigt val.")


meny()