SELECT UPPER(SUBSTR(Name, 1, 1)) AS FirstLetter,
       COUNT(*) AS Tracks
FROM Track
WHERE UPPER(SUBSTR(Name, 1, 1)) BETWEEN 'A' AND 'Z'
GROUP BY FirstLetter
ORDER BY Tracks DESC, FirstLetter
LIMIT 5;