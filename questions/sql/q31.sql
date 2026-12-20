SELECT CustomerId,
       date(MIN(InvoiceDate)) AS FirstPurchase,
       date(MAX(InvoiceDate)) AS LastPurchase,
       CAST(ROUND(julianday(date(MAX(InvoiceDate))) - julianday(date(MIN(InvoiceDate)))) AS INTEGER) AS DaysBetween
FROM Invoice
GROUP BY CustomerId
ORDER BY DaysBetween DESC, CustomerId
LIMIT 5;