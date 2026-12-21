SELECT g.Name AS GenreName, COUNT(t.TrackId) AS TrackCount
FROM Genre g
JOIN Track t ON g.GenreId = t.GenreId
WHERE t.Name LIKE '%love%' COLLATE NOCASE
GROUP BY g.GenreId, g.Name
ORDER BY TrackCount DESC
LIMIT 5;
