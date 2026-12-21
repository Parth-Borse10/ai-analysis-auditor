SELECT g.Name AS genre, ROUND(AVG(t.Milliseconds) / 60000.0, 2) AS avg_minutes
FROM Genre g
JOIN Track t ON t.GenreId = g.GenreId
GROUP BY g.GenreId
ORDER BY AVG(t.Milliseconds) DESC
LIMIT 5;