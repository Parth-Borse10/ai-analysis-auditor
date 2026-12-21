SELECT Name, Milliseconds FROM Track WHERE Milliseconds = (SELECT MAX(Milliseconds) FROM Track)
UNION ALL
SELECT Name, Milliseconds FROM Track WHERE Milliseconds = (SELECT MIN(Milliseconds) FROM Track);
