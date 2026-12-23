# Python - Server-Side Rendering

## Description

This project introduces server-side rendering using Python,
Flask and the Jinja templating engine. It explores dynamic
content generation, reusable templates and data processing
from JSON, CSV and SQLite databases.

## Learning Objectives

- Understand server-side and client-side rendering.
- Understand the benefits of server-side rendering.
- Implement server-side rendering using Flask.
- Generate dynamic HTML using Jinja templates.
- Read and display JSON, CSV and SQLite data.
- Handle dynamic content and user inputs.

## Tasks

| Task | File | Description |
| --- | --- | --- |
| 0 | task_00_intro.py | Generate personalized invitation files using string templating, input validation and file operations. |
| 1 | task_01_jinja.py | Create a Flask application with three routes and reusable Jinja HTML templates. |
| 2 | task_02_logic.py | Render JSON data dynamically using Jinja loops and conditional statements. |
| 3 | task_03_files.py | Display and filter products from JSON and CSV files using Flask query parameters. |
| 4 | task_04_db.py | Display products using JSON, CSV and SQLite. |

## Task 0 Testing

Run the provided local testing program:

    python3 main_00.py

The program generates sequential invitation files and replaces
missing attendee information with N/A.

Existing output files are preserved to prevent accidental
overwriting.

## Task 1 Testing

Activate the Python virtual environment and install Flask.

Run the Flask application:

    python task_01_jinja.py

Open http://localhost:5000/ in a web browser.
The application provides Home, About and Contact pages
with shared header and footer templates.

## Task 2 Testing

Run the Flask application:

    python task_02_logic.py

Open http://localhost:5000/items in a browser.

The application reads items.json and displays the items using Jinja loops and conditional statements.

An empty list displays the message No items found.
Changes to the JSON data appear after refreshing the page.

## Task 3 Testing

Run the Flask application:

    python task_03_files.py

Example URLs:

- http://localhost:5000/products?source=json
- http://localhost:5000/products?source=csv
- http://localhost:5000/products?source=json&id=1
- http://localhost:5000/products?source=csv&id=2

Invalid sources display Wrong source.
Invalid or nonexistent IDs display Product not found.
The application uses a shared Jinja template to display products from either data format.

## Task 4 Testing

Run the application:

    python task_04_db.py

Supported data sources:

- JSON: products.json
- CSV: products.csv
- SQLite: products.db

Example URLs:

- http://localhost:5000/products?source=json
- http://localhost:5000/products?source=csv
- http://localhost:5000/products?source=sql
- http://localhost:5000/products?source=sql&id=1

All sources use the existing product_display.html template.

Error messages:

- Wrong source
- Product not found
- Database error
