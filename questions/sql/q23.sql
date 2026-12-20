SELECT p.PlaylistId,
       p.Name,
       COUNT(pt.TrackId) AS Tracks,
       ROUND(SUM(t.Milliseconds) / 60000.0, 1) AS Minutes
FROM Playlist p
JOIN PlaylistTrack pt ON pt.PlaylistId = p.PlaylistId
JOIN Track t ON t.TrackId = pt.TrackId
GROUP BY p.PlaylistId
ORDER BY Tracks DESC, p.PlaylistId
LIMIT 5;