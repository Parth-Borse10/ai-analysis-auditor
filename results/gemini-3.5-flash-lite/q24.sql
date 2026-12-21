SELECT 
    Country,
    COUNT(CustomerId) AS TotalCustomers,
    SUM(CASE WHEN Company IS NOT NULL AND Company != '' THEN 1 ELSE 0 END) AS CustomersWithCompany,
    SUM(CASE WHEN Company IS NULL OR Company = '' THEN 1 ELSE 0 END) AS CustomersWithoutCompany
FROM Customer
GROUP BY Country;
