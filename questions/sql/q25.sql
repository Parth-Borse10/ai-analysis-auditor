SELECT g.Name AS Genre,
       COUNT(*) AS LongTracks
FROM Track t
JOIN Genre g ON g.GenreId = t.GenreId
WHERE t.Milliseconds > (
    SELECT AVG(t2.Milliseconds)
    FROM Track t2
    WHERE t2.GenreId = t.GenreId
)
GROUP BY g.GenreId
ORDER BY LongTracks DESC, Genre;