SELECT e.FirstName || ' ' || e.LastName AS sales_rep,
       ROUND(SUM(i.Total), 2)           AS revenue
FROM Employee e
JOIN Customer c ON c.SupportRepId = e.EmployeeId
JOIN Invoice  i ON i.CustomerId   = c.CustomerId
GROUP BY e.EmployeeId
ORDER BY revenue DESC;