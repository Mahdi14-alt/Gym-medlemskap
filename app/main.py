import mysql.connector

db = mysql.connector.connect(
    host = "localhost",
    port =3312,
    user="root",
    password= "GymRoot_2026!",
    database= "GymDB"
)

cursor = db.cursor()

namn = input("Skriv medlemmens namn: ")

cursor.execute(
    "SELECT * FROM Members WHERE full_name = %s",
    (namn,)
)

medlemmar = cursor.fetchall()

if medlemmar:
    for medlem in medlemmar:
        print(medlem)
else:
    print(" Medlem hittades inte!")

db.close()




