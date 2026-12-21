SELECT c.Country, c.FirstName, c.LastName, SUM(i.Total) AS TotalSpent
FROM Customer c
JOIN Invoice i ON c.CustomerId = i.CustomerId
GROUP BY c.Country
HAVING TotalSpent = (
    SELECT MAX(CountryTotal)
    FROM (
        SELECT SUM(i2.Total) AS CountryTotal
        FROM Customer c2
        JOIN Invoice i2 ON c2.CustomerId = i2.CustomerId
        WHERE c2.Country = c.Country
        GROUP BY c2.CustomerId
    )
)
ORDER BY c.Country;
