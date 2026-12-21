SELECT BillingCountry, AVG(Total) AS AverageInvoiceValue
FROM Invoice
GROUP BY BillingCountry;
