SELECT 
    mt.Name AS MediaType,
    SUM(il.UnitPrice * il.Quantity) AS Revenue
FROM MediaType mt
JOIN Track t ON mt.MediaTypeId = t.MediaTypeId
JOIN InvoiceLine il ON t.TrackId = il.TrackId
GROUP BY mt.MediaTypeId, mt.Name
ORDER BY Revenue DESC;
