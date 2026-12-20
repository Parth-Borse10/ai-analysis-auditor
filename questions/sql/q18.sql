SELECT g.Name AS Genre,
       COUNT(*) AS UnsoldTracks
FROM Track t
JOIN Genre g ON g.GenreId = t.GenreId
WHERE NOT EXISTS (
    SELECT 1 FROM InvoiceLine il WHERE il.TrackId = t.TrackId
)
GROUP BY g.GenreId
ORDER BY UnsoldTracks DESC, Genre;