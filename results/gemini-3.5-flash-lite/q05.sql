SELECT 
    STRFTIME('%Y', InvoiceDate) AS Year, 
    SUM(Total) AS TotalRevenue
FROM Invoice
GROUP BY Year
ORDER BY Year;
