
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    port=3312,
    user="root",
    password="GymRoot_2026!",
    database="GymDB"
)

cursor = db.cursor()

while True:
    print("\n--- GYM MENY ---")
    print("1. Lägg till medlemskap")
    print("2. Ta bort medlemskap")
    print("3. Sök medlemskap")
    print("4. Visa alla medlemskap")
    print("5. Visa statistik")
    print("6. Boka träningspass")
    print("7. Avsluta")

    val = input("Välj: ")

    if val == "1":
        namn = input("Medlemmens namn: ")
        plan = input("Planens namn: ")
        start = input("Startdatum: ")
        slut = input("Slutdatum: ")

        cursor.execute("SELECT member_id FROM Members WHERE full_name = %s", (namn,))
        medlem = cursor.fetchone()

        if not medlem:
            cursor.execute(
                "INSERT INTO Members (full_name, email, registered_at) VALUES (%s, %s, CURDATE())",
                (namn, namn + "@gmail.com")
            )
            member_id = cursor.lastrowid
        else:
            member_id = medlem[0]

        cursor.execute("SELECT plan_id FROM Plans WHERE plan_name = %s", (plan,))
        vald_plan = cursor.fetchone()

        if vald_plan:
            cursor.execute(
                "INSERT INTO Memberships (member_id, plan_id, start_date, end_date, status) VALUES (%s, %s, %s, %s, 'Active')",
                (member_id, vald_plan[0], start, slut)
            )

            db.commit()
            print("Medlem och medlemskap tillagda!")
        else:
            db.rollback()
            print("Planen hittades inte!")
    elif val == "2":
        namn = input("Skriv namn: ")

        cursor.execute("""
            DELETE Memberships FROM Memberships
            JOIN Members ON Memberships.member_id = Members.member_id
            WHERE Members.full_name = %s
        """, (namn,))

        db.commit()
        print("Medlemskap borttaget!")

    elif val == "3":
        namn = input("Skriv namn: ")

        cursor.execute("""
            SELECT Members.full_name, Plans.plan_name, Memberships.status
            FROM Memberships
            JOIN Members ON Memberships.member_id = Members.member_id
            JOIN Plans ON Memberships.plan_id = Plans.plan_id
            WHERE Members.full_name = %s
        """, (namn,))

        resultat = cursor.fetchall()
        if resultat:
            for rad in resultat:
                print(rad)
            
        else:
            print("Medlem hittades inte! ")

    elif val == "4":
        cursor.execute("""
            SELECT Members.full_name, Plans.plan_name, Memberships.status
            FROM Memberships
            JOIN Members ON Memberships.member_id = Members.member_id
            JOIN Plans ON Memberships.plan_id = Plans.plan_id
        """)

        for rad in cursor.fetchall():
            print(rad)

    elif val == "5":
        cursor.execute("""
            SELECT plan_name, COUNT(membership_id)
            FROM Plans
            JOIN Memberships USING (plan_id)
            GROUP BY plan_name
        """)

        for rad in cursor.fetchall():
            print(rad)

    elif val == "6":
        namn = input("Medlemmens namn: ")

        cursor.execute("SELECT class_name FROM Classes")
        for rad in cursor.fetchall():
            print(rad[0])
        pass_namn = input("Träningspassets namn: ")
        datum = input("Bokningsdatum: ")

        cursor.execute("SELECT member_id FROM Members WHERE full_name = %s", (namn,))
        medlem = cursor.fetchone()

        cursor.execute("SELECT class_id FROM Classes WHERE class_name = %s", (pass_namn,))
        traningspass = cursor.fetchone()

        if medlem and traningspass:
            cursor.execute("INSERT INTO Bookings (member_id, class_id, booking_date, status) VALUES (%s, %s, %s, 'Booked')",
                           (medlem[0], traningspass[0], datum))
            db.commit()
            print("Träningspass bokat!")
        else:
            print("Medlem eller träningspass hittades inte!")

    elif val == "7":
        break

    else:
        print("Fel val!")

cursor.close()
db.close()

print("Programmet avslutat!")
