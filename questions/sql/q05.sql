SELECT
    strftime('%Y', InvoiceDate) AS year,
    ROUND(SUM(Total), 2) AS revenue
FROM Invoice
GROUP BY year
ORDER BY year;