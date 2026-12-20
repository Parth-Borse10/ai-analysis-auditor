SELECT strftime('%Y', i.InvoiceDate) AS Year,
       ROUND(SUM(CASE WHEN il.UnitPrice < 1 THEN il.UnitPrice * il.Quantity ELSE 0 END), 2) AS StandardRevenue,
       ROUND(SUM(CASE WHEN il.UnitPrice >= 1 THEN il.UnitPrice * il.Quantity ELSE 0 END), 2) AS PremiumRevenue,
       ROUND(SUM(il.UnitPrice * il.Quantity), 2) AS TotalRevenue
FROM Invoice i
JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
GROUP BY Year
ORDER BY Year;