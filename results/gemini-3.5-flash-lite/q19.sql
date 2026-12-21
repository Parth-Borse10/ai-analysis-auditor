SELECT 
    strftime('%Y', i.InvoiceDate) AS Year,
    SUM(CASE WHEN il.UnitPrice < 1.00 THEN il.UnitPrice * il.Quantity ELSE 0 END) AS StandardRevenue,
    SUM(CASE WHEN il.UnitPrice >= 1.00 THEN il.UnitPrice * il.Quantity ELSE 0 END) AS PremiumRevenue,
    SUM(il.UnitPrice * il.Quantity) AS TotalRevenue
FROM Invoice i
JOIN InvoiceLine il ON i.InvoiceId = il.InvoiceId
GROUP BY Year
ORDER BY Year;
