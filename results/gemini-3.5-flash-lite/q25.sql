SELECT g.Name, COUNT(t.TrackId) AS TrackCount
FROM Track t
JOIN Genre g ON t.GenreId = g.GenreId
WHERE t.Milliseconds > (
    SELECT AVG(sub.Milliseconds)
    FROM Track sub
    WHERE sub.GenreId = t.GenreId
)
GROUP BY g.GenreId, g.Name;
