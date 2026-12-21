SELECT c.CustomerId, c.FirstName || ' ' || c.LastName AS customer,
       date(MAX(i.InvoiceDate)) AS last_purchase
FROM Customer c
JOIN Invoice i ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId
HAVING date(MAX(i.InvoiceDate)) < (SELECT date(MAX(InvoiceDate), '-6 months') FROM Invoice)
ORDER BY last_purchase, c.CustomerId;