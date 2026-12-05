import sqlite3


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

        print("Databasen skapad")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


def lagg_till_bokning():

    try:

        namn = input("Ange namn: ")
        datum = input("Ange datum: ")
        plats = input("Ange plats: ")

        conn = sqlite3.connect("bokningar.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO bokningar (namn, datum, plats) VALUES (?, ?, ?)",
            (namn, datum, plats)
        )

        conn.commit()
        conn.close()

        print("Bokning sparad!")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)    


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

def ta_bort_bokning():

    try:

        id_nummer = int(input("Ange ID på bokningen som ska tas bort: "))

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
