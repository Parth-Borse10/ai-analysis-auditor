SELECT 
    Country, 
    AVG(CustomerTotal) AS AvgTotalSpend
FROM (
    SELECT 
        c.Country, 
        c.CustomerId, 
        SUM(i.Total) AS CustomerTotal
    FROM Customer c
    JOIN Invoice i ON c.CustomerId = i.CustomerId
    GROUP BY c.Country, c.CustomerId
)
GROUP BY Country;
