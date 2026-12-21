SELECT 
    g.Name AS GenreName,
    COUNT(DISTINCT t.TrackId) AS TrackCount,
    SUM(il.UnitPrice * il.Quantity) AS TotalRevenue
FROM Genre g
LEFT JOIN Track t ON g.GenreId = t.GenreId
LEFT JOIN InvoiceLine il ON t.TrackId = il.TrackId
GROUP BY g.GenreId, g.Name;
