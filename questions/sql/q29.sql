SELECT a.AlbumId,
       a.Title,
       COUNT(*) AS Tracks
FROM Album a
JOIN Track t ON t.AlbumId = a.AlbumId
LEFT JOIN (SELECT DISTINCT TrackId FROM InvoiceLine) s ON s.TrackId = t.TrackId
GROUP BY a.AlbumId
HAVING COUNT(*) = COUNT(s.TrackId)
ORDER BY Tracks DESC, a.AlbumId
LIMIT 10;