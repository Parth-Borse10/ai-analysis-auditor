SELECT g.Name AS genre,
       SUM(il.Quantity) AS units_sold
FROM InvoiceLine il
JOIN Track t ON t.TrackId = il.TrackId
JOIN Genre g ON g.GenreId = t.GenreId
GROUP BY g.GenreId, g.Name
ORDER BY units_sold DESC, genre
LIMIT 5;