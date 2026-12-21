SELECT 
    g.Name AS Genre,
    SUM(il.Quantity) AS UnitsSold
FROM Genre g
JOIN Track t ON g.GenreId = t.GenreId
JOIN InvoiceLine il ON t.TrackId = il.TrackId
GROUP BY g.GenreId, g.Name
ORDER BY UnitsSold DESC
LIMIT 5;
