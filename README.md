# Shelf & Reel – Movie and Book Library Management System

**Internship Project | Naviotech Solutions**

## 1. Project Overview

Shelf & Reel is a web-based Movie and Book Library Management System developed using Python Flask and MySQL. It allows users to maintain a centralised collection of movies and books, search for records, filter items and navigate through records using pagination.

## 2. Problem Statement

Managing movie and book collections manually through notes or spreadsheets can make it difficult to organise, search and retrieve information. It can also lead to duplicate entries and inconsistent records.

Shelf & Reel provides a simple and organised web application to manage these collections efficiently.

## 3. Project Objectives

- Develop a web application to manage movie and book records.
- Store information permanently using MySQL.
- Enable quick searching by title.
- Provide filtering by item type and genre.
- Implement database pagination.
- Validate user input and prevent duplicate entries.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Webpage structure |
| CSS3 | User interface styling |
| JavaScript | Frontend functionality |
| Python | Backend programming |
| Flask | Web framework and API |
| MySQL | Relational database |
| MySQL Connector | Python–MySQL connectivity |
| Git and GitHub | Version control and project hosting |

## 5. Features

1. **Add Items:** Add movies and books with title, genre and rating.
2. **View Collection:** Display stored movie and book records.
3. **Search:** Search records by title.
4. **Filter:** Filter records by movie/book type and genre.
5. **Pagination:** Display six records per page using SQL LIMIT and OFFSET.
6. **Input Validation:** Validate title, genre, rating and item type.
7. **Duplicate Prevention:** Prevent duplicate records of the same title and type.

## 6. Database Design

Database name: `movie_book_library`

Table name: `items`

| Column | Description |
|---|---|
| id | Primary key, auto-increment |
| title | Movie or book title |
| genre | Genre of the item |
| rating | Rating between 0 and 10 |
| item_type | Movie or book |
| created_at | Record creation timestamp |

A unique constraint on `title` and `item_type` prevents duplicate entries of the same item type.

## 7. Project Structure

```text
movie-book-library/            (repository)
├── README.md
└── movie-book-library/        (project folder)
    ├── backend/
    │   └── app.py
    ├── frontend/
    │   ├── index.html
    │   ├── style.css
    │   └── script.js
    ├── database/
    │   ├── schema.sql
    │   └── queries.sql
    ├── screenshots/
    ├── .gitignore
    ├── README.md
    └── requirements.txt
```

## 8. Installation and Setup

### Prerequisites

- Python 3
- MySQL Server
- MySQL Workbench (recommended)
- Web browser

### Step 1: Clone the repository

```powershell
git clone https://github.com/samikshatiwari212/movie-book-library.git
cd movie-book-library/movie-book-library
```

### Step 2: Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Set up the database

Open MySQL Workbench and execute the `database/schema.sql` file. This creates the database, table and sample records.

### Step 5: Run the application

```powershell
python backend/app.py
```

Enter your MySQL root password when asked. The password stays hidden while you type and is not stored in the code.

Then open <http://127.0.0.1:5000/> in your browser.

The default settings are host `localhost`, port `3306`, user `root` and database `movie_book_library`. They can be changed with the `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_NAME` and `DB_PASSWORD` environment variables.

## 9. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/items` | Retrieve library records |
| GET | `/api/items?search=Dune` | Search by title |
| GET | `/api/items?type=book` | Filter by item type |
| GET | `/api/items?genre=Sci-Fi` | Filter by genre |
| GET | `/api/items?page=2` | Retrieve the second page |
| POST | `/api/items` | Add a new library item |

### Sample POST request

```json
{
  "title": "The Dark Knight",
  "genre": "Action",
  "rating": 9.0,
  "item_type": "movie"
}
```

## 10. Testing

The following application features were tested:

- Adding new movie and book records.
- Searching for items by title.
- Filtering by movie/book type.
- Filtering by genre.
- Navigating between pages.
- Displaying records stored in MySQL.

The tested features worked as expected.

## 11. Future Scope

- User authentication and personal collections.
- Edit and delete functionality.
- Advanced search and sorting.
- User reviews and recommendations.

## 12. Conclusion

Shelf & Reel demonstrates the development of a database-driven web application using HTML, CSS, JavaScript, Python Flask and MySQL.

The project provides practical experience in frontend development, backend API implementation, database connectivity, SQL queries, input validation and pagination.

Developed as an internship project at Naviotech Solutions.
 
## Screenshots 
 
![Home page](movie-book-library/screenshots/home.png) 
 
![Search](movie-book-library/screenshots/search.png) 
