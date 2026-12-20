SELECT e.EmployeeId,
       e.FirstName || ' ' || e.LastName AS Employee,
       e.Title,
       m.FirstName || ' ' || m.LastName AS Manager
FROM Employee e
LEFT JOIN Employee m ON m.EmployeeId = e.ReportsTo
ORDER BY e.EmployeeId;