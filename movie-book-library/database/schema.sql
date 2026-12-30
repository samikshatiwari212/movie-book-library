CREATE DATABASE IF NOT EXISTS movie_book_library;
USE movie_book_library;
CREATE TABLE IF NOT EXISTS items (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(150) NOT NULL,
  genre VARCHAR(50) NOT NULL,
  rating DECIMAL(3,1) NOT NULL CHECK (rating BETWEEN 0 AND 10),
  item_type ENUM('movie','book') NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY unique_item (title, item_type)
);
INSERT IGNORE INTO items (title, genre, rating, item_type) VALUES
('3 Idiots','Comedy',8.4,'movie'), ('Interstellar','Sci-Fi',8.7,'movie'),
('Dangal','Drama',8.3,'movie'), ('Inception','Sci-Fi',8.8,'movie'),
('Wings of Fire','Biography',8.9,'book'), ('The Alchemist','Fiction',8.0,'book'),
('Dune','Sci-Fi',8.6,'book'), ('The Guide','Fiction',7.8,'book');
