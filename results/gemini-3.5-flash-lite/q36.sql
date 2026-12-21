SELECT c.CustomerId, c.FirstName, c.LastName
FROM Customer c
WHERE c.CustomerId NOT IN (
    SELECT DISTINCT i.CustomerId
    FROM Invoice i
    WHERE i.InvoiceDate >= date((SELECT MAX(InvoiceDate) FROM Invoice), '-6 month')
);
