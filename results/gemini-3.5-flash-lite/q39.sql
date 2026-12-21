SELECT 
    Album.Title AS AlbumTitle,
    SUM(InvoiceLine.UnitPrice * InvoiceLine.Quantity) AS TotalRevenue
FROM Album
JOIN Track ON Album.AlbumId = Track.AlbumId
JOIN InvoiceLine ON Track.TrackId = InvoiceLine.TrackId
GROUP BY Album.AlbumId, Album.Title
ORDER BY TotalRevenue DESC
LIMIT 5;
