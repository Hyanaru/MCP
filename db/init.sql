-- Fictional visit calendar for the public MCP lab.
-- Safe to load into an empty demo database. It does not describe a production system.

CREATE TABLE visit_days (
  id INT AUTO_INCREMENT PRIMARY KEY,
  visit_date DATE NOT NULL UNIQUE,
  is_open TINYINT NOT NULL
);

CREATE TABLE visit_slots (
  id INT AUTO_INCREMENT PRIMARY KEY,
  day_id INT NOT NULL,
  label VARCHAR(16) NOT NULL,
  capacity INT NOT NULL,
  seats_taken INT NOT NULL,
  CONSTRAINT fk_slot_day FOREIGN KEY (day_id) REFERENCES visit_days(id)
);

CREATE TABLE reservations (
  id INT AUTO_INCREMENT PRIMARY KEY,
  slot_id INT NOT NULL,
  party_label VARCHAR(80) NOT NULL,
  party_size INT NOT NULL,
  status VARCHAR(24) NOT NULL,
  reference_code VARCHAR(12) NOT NULL UNIQUE,
  CONSTRAINT fk_reservation_slot FOREIGN KEY (slot_id) REFERENCES visit_slots(id)
);

INSERT INTO visit_days (visit_date, is_open) VALUES
  ('2026-06-12', 1),
  ('2026-06-13', 1),
  ('2026-06-14', 1),
  ('2026-06-15', 0);

INSERT INTO visit_slots (day_id, label, capacity, seats_taken)
SELECT id, 'morning', 12, 4 FROM visit_days WHERE visit_date = '2026-06-14'
UNION ALL
SELECT id, 'afternoon', 12, 9 FROM visit_days WHERE visit_date = '2026-06-14';

INSERT INTO reservations (slot_id, party_label, party_size, status, reference_code)
SELECT id, 'Gruppo Riva', 4, 'confirmed', 'VELA1401'
FROM visit_slots WHERE label = 'morning'
UNION ALL
SELECT id, 'Gruppo Costa', 3, 'confirmed', 'VELA1402'
FROM visit_slots WHERE label = 'afternoon'
UNION ALL
SELECT id, 'Gruppo Neri', 6, 'confirmed', 'VELA1403'
FROM visit_slots WHERE label = 'afternoon';
