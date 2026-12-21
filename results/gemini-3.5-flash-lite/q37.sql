SELECT 
    g.Name AS Genre,
    ROUND(AVG(t.Milliseconds) / 60000.0, 2) AS AverageTrackLengthMinutes
FROM Genre g
JOIN Track t ON g.GenreId = t.GenreId
GROUP BY g.GenreId, g.Name
ORDER BY AVG(t.Milliseconds) DESC
LIMIT 5;
