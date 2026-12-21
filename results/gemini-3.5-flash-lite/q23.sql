SELECT 
    p.Name AS PlaylistName,
    COUNT(pt.TrackId) AS TrackCount,
    SUM(t.Milliseconds) / 60000.0 AS DurationMinutes
FROM Playlist p
JOIN PlaylistTrack pt ON p.PlaylistId = pt.PlaylistId
JOIN Track t ON pt.TrackId = t.TrackId
GROUP BY p.PlaylistId, p.Name
ORDER BY TrackCount DESC
LIMIT 5;
