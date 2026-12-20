SELECT Country,
       COUNT(*) AS Customers,
       COUNT(Company) AS WithCompany,
       COUNT(*) - COUNT(Company) AS WithoutCompany
FROM Customer
GROUP BY Country
ORDER BY Customers DESC, Country;