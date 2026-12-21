SELECT COUNT(*) 
FROM Artist 
WHERE ArtistId NOT IN (SELECT ArtistId FROM Album);
