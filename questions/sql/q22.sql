WITH first_purchase AS (
    SELECT CustomerId, MIN(InvoiceDate) AS FirstDate
    FROM Invoice
    GROUP BY CustomerId
)
SELECT strftime('%Y', FirstDate) AS Year,
       COUNT(*) AS NewCustomers
FROM first_purchase
GROUP BY Year
ORDER BY Year;