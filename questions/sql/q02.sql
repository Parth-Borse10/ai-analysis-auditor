SELECT
    BillingCountry As country,
    ROUND(SUM(Total), 2)As revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC, country;

