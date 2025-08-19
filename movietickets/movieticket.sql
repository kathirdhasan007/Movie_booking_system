CREATE DATABASE movie_booking_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use  movie_booking_db;
SHOW TABLES;
SHOW CREATE TABLE booking_seat;
SHOW CREATE TABLE booking_screen;
SHOW CREATE TABLE booking_movie;
SHOW CREATE TABLE booking_showseat;

describe booking_movie;

select * from booking_seat;

INSERT INTO booking_movie (title, duration_minutes) VALUES
('Inception', 148),
('Interstellar', 169);

INSERT INTO booking_seat (screen_id, `row`, col, label) VALUES

(1, 1, 1, 'A1'), (1, 1, 2, 'A2'), (1, 1, 3, 'A3'), (1, 1, 4, 'A4'), (1, 1, 5, 'A5'), (1, 1, 6, 'A6'),

(1, 2, 1, 'B1'), (1, 2, 2, 'B2'), (1, 2, 3, 'B3'), (1, 2, 4, 'B4'), (1, 2, 5, 'B5'), (1, 2, 6, 'B6'),

(1, 3, 1, 'C1'), (1, 3, 2, 'C2'), (1, 3, 3, 'C3'), (1, 3, 4, 'C4'), (1, 3, 5, 'C5'), (1, 3, 6, 'C6'),

(1, 4, 1, 'D1'), (1, 4, 2, 'D2'), (1, 4, 3, 'D3'), (1, 4, 4, 'D4'), (1, 4, 5, 'D5'), (1, 4, 6, 'D6'),

(1, 5, 1, 'E1'), (1, 5, 2, 'E2'), (1, 5, 3, 'E3'), (1, 5, 4, 'E4'), (1, 5, 5, 'E5'), (1, 5, 6, 'E6');

INSERT INTO booking_show (movie_id, screen_id, start_time) VALUES
(1, 1, '2025-08-14 14:00:00'),
(2, 1, '2025-08-14 18:00:00');


INSERT INTO booking_showseat (show_id, seat_id, is_booked) VALUES
-- Show 1
(1, 1, FALSE), (1, 2, FALSE), (1, 3, FALSE), (1, 4, FALSE), (1, 5, FALSE), (1, 6, FALSE),
(1, 7, FALSE), (1, 8, FALSE), (1, 9, FALSE), (1, 10, FALSE), (1, 11, FALSE), (1, 12, FALSE),
(1, 13, FALSE), (1, 14, FALSE), (1, 15, FALSE), (1, 16, FALSE), (1, 17, FALSE), (1, 18, FALSE),
(1, 19, FALSE), (1, 20, FALSE), (1, 21, FALSE), (1, 22, FALSE), (1, 23, FALSE), (1, 24, FALSE),
(1, 25, FALSE), (1, 26, FALSE), (1, 27, FALSE), (1, 28, FALSE), (1, 29, FALSE), (1, 30, FALSE),

(2, 1, FALSE), (2, 2, FALSE), (2, 3, FALSE), (2, 4, FALSE), (2, 5, FALSE), (2, 6, FALSE),
(2, 7, FALSE), (2, 8, FALSE), (2, 9, FALSE), (2, 10, FALSE), (2, 11, FALSE), (2, 12, FALSE),
(2, 13, FALSE), (2, 14, FALSE), (2, 15, FALSE), (2, 16, FALSE), (2, 17, FALSE), (2, 18, FALSE),
(2, 19, FALSE), (2, 20, FALSE), (2, 21, FALSE), (2, 22, FALSE), (2, 23, FALSE), (2, 24, FALSE),
(2, 25, FALSE), (2, 26, FALSE), (2, 27, FALSE), (2, 28, FALSE), (2, 29, FALSE), (2, 30, FALSE);

INSERT INTO booking_showseat (show_id, seat_id, is_booked) VALUES

(1, 1, FALSE), (1, 2, FALSE), (1, 3, FALSE), (1, 4, FALSE),
(1, 5, FALSE), (1, 6, FALSE), (1, 7, FALSE), (1, 8, FALSE),

(2, 1, FALSE), (2, 2, FALSE), (2, 3, FALSE), (2, 4, FALSE),
(2, 5, FALSE), (2, 6, FALSE), (2, 7, FALSE), (2, 8, FALSE);