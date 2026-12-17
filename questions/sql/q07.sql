SELECT BillingCountry AS country,
       ROUND(AVG(Total), 2) AS avg_invoice_value
FROM Invoice
GROUP BY BillingCountry
ORDER BY avg_invoice_value DESC, country;