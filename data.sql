-- Testovací data
INSERT INTO mista (id, nazev) 
VALUES 
(1, 'park'), 
(2, 'údolí Staviště'), 
(3, 'vysílač'), 
(4, 'balkon'),
(5, 'škola');

INSERT INTO nalezy (id, nazev, id_mista, datum, poznamka)
VALUES
  (1, 'datel černý', 1, '2026-10-20', NULL),
  (2, 'javor babyka', 1, '2026-11-26', NULL),
  (3, 'blboun nejapný', 5, '2026-12-03', NULL),
  (4, 'hýl obecný', 4, '2026-12-03', NULL),
  (5, 'lýkovec jedovatý', 2, '2025-04-02', NULL),
  (6, 'kobylka zelená', 4, '2023-06-05', 'samec'),
  (7, 'smrk ztepilý', 2, '2026-12-10', NULL);