SELECT COUNT(*) AS artists_without_albums
FROM Artist ar
WHERE NOT EXISTS (SELECT 1 FROM Album al WHERE al.ArtistId = ar.ArtistId);