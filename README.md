



# Gym Membership System

# Beskrivning
GymDB är en databas för att hantera ett gym och dess medlemmar.

Databasen används för att lagra och organisera information om medlemmar, medlemskap, medlemsplaner, betalningar, träningspass och bokningar.

Systemet gör det möjligt att se vilka personer som är medlemmar, vilken medlemsplan de har, vilka betalningar som har registrerats och vilka träningspass de har bokat.

Databasen innehåller sex tabeller:

- Members – sparar information om gymmets medlemmar.
- Plans – sparar information om medlemsplaner och priser.
- Memberships – kopplar medlemmar till deras medlemsplaner.
- Payments – sparar information om betalningar.
- Classes – sparar information om träningspass och instruktörer.
- Bookings – sparar information om medlemmarnas bokningar av träningspass.

Syftet med projektet är att skapa en strukturerad databas där informationen kan lagras, sökas, uppdateras och hanteras med SQL.

# Databas
Databasen heter GymDB.

Den innehåller följande tabeller:
- Members
- Plans
- Memberships
- Payments
- Classes
- Bookings

# Verktyg
- MySQL 8.4
- DBeaver
- Python
- Visual Studio Code




## Starta programmet

1. Starta MySQL-databasen i Docker.
2. Öppna projektmappen i terminalen.
3. Starta programmet med:

python3 app/main.py

## Programmets meny

Programmet har följande meny:

1. Lägg till medlemskap
2. Ta bort medlemskap
3. Sök medlemskap
4. Visa alla medlemskap
5. Visa statistik
6. Boka träningspass
7. Avsluta