from databasmodul import *

skapa_databas()

while True:

    print(" Bokningssystem ")
    print("1. Lägg till bokning")
    print("2. Visa alla bokningar")
    print("3. Ta bort bokning")
    print("4. Avsluta")

    val = input("Välj alternativ: ")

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