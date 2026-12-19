WITH track_counts AS (
    SELECT GenreId, COUNT(*) AS Tracks
    FROM Track
    GROUP BY GenreId
),
genre_revenue AS (
    SELECT t.GenreId, SUM(il.UnitPrice * il.Quantity) AS Revenue
    FROM InvoiceLine il
    JOIN Track t ON t.TrackId = il.TrackId
    GROUP BY t.GenreId
)
SELECT
    g.Name AS Genre,
    COALESCE(tc.Tracks, 0) AS Tracks,
    ROUND(COALESCE(gr.Revenue, 0), 2) AS Revenue
FROM Genre g
LEFT JOIN track_counts tc ON tc.GenreId = g.GenreId
LEFT JOIN genre_revenue gr ON gr.GenreId = g.GenreId
ORDER BY Revenue DESC, g.Name;