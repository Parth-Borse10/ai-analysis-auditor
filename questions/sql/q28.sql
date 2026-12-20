SELECT 'Longest' AS Kind, TrackId, Name, Milliseconds
FROM (SELECT * FROM Track ORDER BY Milliseconds DESC, TrackId LIMIT 1)
UNION ALL
SELECT 'Shortest' AS Kind, TrackId, Name, Milliseconds
FROM (SELECT * FROM Track ORDER BY Milliseconds ASC, TrackId LIMIT 1);