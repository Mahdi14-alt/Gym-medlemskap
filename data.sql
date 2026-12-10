USE GymDB;

INSERT INTO Members (full_name, email, registered_at)
VALUES
('Mahdi Azizi', 'Mahdi@gmail.com', '2026-01-10'),
('Sara Ahmed', 'sara@gmail.com', '2026-01-15'),
('Omar Ali', 'omar@gmail.com', '2026-02-01'),
('Adam Karlsson', 'adam@gmail.com', '2026-02-10'),
('Lina Andersson', 'lina@gmail.com', '2026-02-15');
 


INSERT INTO Plans (plan_name, price, duration_months)
VALUES
('Basic', 299.00, 1),
('Premium', 499.00, 1),
('Yearly', 3999.00, 12);




INSERT INTO Memberships
(member_id, plan_id, start_date, end_date, status)
VALUES
(1, 1, '2026-01-10', '2026-02-10', 'Active'),
(2, 2, '2026-01-15', '2026-02-15', 'Active'),
(3, 3, '2026-02-01', '2027-02-01', 'Active'),
(4, 1, '2026-02-10', '2026-03-10', 'Inactive'),
(5, 2, '2026-02-15', '2026-03-15', 'Active');



INSERT INTO Payments (membership_id, amount, payment_date)
VALUES
(1, 299.00, '2026-01-10'),
(2, 499.00, '2026-01-15'),
(3, 3999.00, '2026-02-01'),
(4, 299.00, '2026-02-10'),
(5, 499.00, '2026-02-15');


INSERT INTO Classes
(class_name, instructor_name, class_date, capacity)
VALUES
('Yoga', 'Anna', '2026-12-05 10:00:00', 15),
('Spinning', 'Erik', '2026-12-06 12:00:00', 20),
('Boxing', 'Lisa', '2026-12-07 15:00:00', 10);


INSERT INTO Bookings
(member_id, class_id, booking_date, status)
VALUES
(1, 1, '2026-12-01', 'Booked'),
(1, 2, '2026-12-01', 'Booked'),
(2, 1, '2026-12-02', 'Booked'),
(3, 3, '2026-12-02', 'Booked'),
(4, 2, '2026-12-03', 'Booked'),
(5, 3, '2026-12-03', 'Booked');








