SELECT g.Name, COUNT(t.TrackId) AS UnsoldTracksCount
FROM Genre g
JOIN Track t ON g.GenreId = t.GenreId
WHERE t.TrackId NOT IN (SELECT TrackId FROM InvoiceLine)
GROUP BY g.Name;
