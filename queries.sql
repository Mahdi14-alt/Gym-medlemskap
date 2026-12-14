USE GymDB;

SHOW TABLES;


UPDATE Members
SET email = 'mahdi@gmail.com'
WHERE member_id = 1;

INSERT INTO Members (full_name, email, registered_at)
VALUES ('Testperson', 'testperson@gymdb.se', '2026-12-03');


DELETE FROM Members
WHERE email = 'testperson@gymdb.se';


SELECT * FROM Members
WHERE full_name = 'Mahdi Azizi';

SELECT * FROM Members
WHERE full_name LIKE 'A%';

SELECT * FROM Members
ORDER BY full_name ASC;

SELECT * FROM Members
ORDER BY full_name ASC
LIMIT 3 OFFSET 0;




SELECT * FROM Payments;



SELECT
    Members.full_name,
    Memberships.start_date,
    Memberships.end_date,
    Memberships.status
FROM Members
JOIN Memberships
ON Members.member_id = Memberships.member_id;


SELECT
    Members.full_name,
    Classes.class_name,
    Bookings.booking_date,
    Bookings.status
FROM Bookings
JOIN Members
ON Bookings.member_id = Members.member_id
JOIN Classes
ON Bookings.class_id = Classes.class_id;


SELECT Plans.plan_name, COUNT(Memberships.membership_id) AS antal_medlemmar
FROM Plans
JOIN Memberships
ON Plans.plan_id = Memberships.plan_id
GROUP BY Plans.plan_name;



CREATE OR REPLACE VIEW MemberDetails AS
SELECT
    Members.full_name,
    Members.email,
    Plans.plan_name,
    Memberships.status
FROM Members
JOIN Memberships
ON Members.member_id = Memberships.member_id
JOIN Plans
ON Memberships.plan_id = Plans.plan_id;

SELECT * FROM MemberDetails;



