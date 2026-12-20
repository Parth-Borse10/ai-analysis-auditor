WITH per_customer AS (
    SELECT CustomerId, COUNT(*) AS Orders
    FROM Invoice
    GROUP BY CustomerId
)
SELECT Orders,
       COUNT(*) AS Customers
FROM per_customer
GROUP BY Orders
ORDER BY Orders;