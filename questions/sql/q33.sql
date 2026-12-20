SELECT g.Name AS Genre,
       COUNT(*) AS LoveTracks
FROM Track t
JOIN Genre g ON g.GenreId = t.GenreId
WHERE t.Name LIKE '%love%'
GROUP BY g.GenreId
ORDER BY LoveTracks DESC, Genre
LIMIT 5;