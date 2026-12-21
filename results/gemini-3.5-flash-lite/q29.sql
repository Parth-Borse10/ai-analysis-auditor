SELECT al.Title
FROM Album al
JOIN Track t ON al.AlbumId = t.AlbumId
GROUP BY al.AlbumId, al.Title
HAVING MIN(
    (SELECT COUNT(*) FROM InvoiceLine il WHERE il.TrackId = t.TrackId)
) > 0
ORDER BY SUM(t.Bytes) DESC
LIMIT 10;
