SELECT c.CustomerId,
       c.FirstName || ' ' || c.LastName AS Customer,
       ROUND(SUM(i.Total), 2) AS Spend2012
FROM Customer c
JOIN Invoice i ON i.CustomerId = c.CustomerId
WHERE i.InvoiceDate >= '2012-01-01'
  AND i.InvoiceDate < '2013-01-01'
GROUP BY c.CustomerId
HAVING ROUND(SUM(i.Total), 2) > 10
ORDER BY Spend2012 DESC, c.CustomerId;
