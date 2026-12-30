USE movie_book_library;
-- Search by title
SELECT * FROM items WHERE title LIKE '%in%';
-- Filter by type and genre
SELECT * FROM items WHERE item_type = 'movie' AND genre = 'Sci-Fi';
-- Pagination: page 2 with 6 items per page
SELECT * FROM items ORDER BY id DESC LIMIT 6 OFFSET 6;
