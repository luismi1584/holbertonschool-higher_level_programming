# Python - Object-relational Mapping

This project explores the integration of Python and MySQL databases
using MySQLdb and SQLAlchemy.

## Learning Objectives

- Connect to a MySQL database from Python.
- Retrieve database records using SELECT queries.
- Insert database records using Python.
- Understand Object-relational Mapping (ORM).
- Map Python classes to MySQL tables.

## Tasks

### Task 0 - Get all states

File: 0-select_states.py

Lists all states from a MySQL database in ascending order by ID
using MySQLdb and command-line arguments.

### Task 1 - Filter states

File: 1-filter_states.py

Lists states whose names begin with an uppercase N in ascending
order by ID.

### Task 2 - Filter states by user input

File: 2-my_filter_states.py

Lists states matching a user-provided name using Python's format
method to construct the SQL query, ordered by ID.

### Task 3 - SQL Injection

File: 3-my_safe_filter_states.py

Safely filters states by user input using parameterized SQL
queries to prevent SQL injection.

### Task 4 - Cities by states

File: 4-cities_by_state.py

Lists all cities with their corresponding state names using
a single SQL INNER JOIN query, ordered by city ID.

### Task 5 - All cities by state

File: 5-filter_cities.py

Lists cities belonging to a specified state using a single
parameterized SQL JOIN query, ordered by city ID.
Displays city names separated by commas.

### Task 6 - First state model

File: model_state.py

Defines the State class using SQLAlchemy ORM and declarative
mapping. Maps the class to the states table with an
auto-incrementing primary key and a required state name.

### Task 7 - All states via SQLAlchemy

File: 7-model_state_fetch_all.py

Retrieves all State objects using a SQLAlchemy session,
ordered by ascending state ID. Displays each state's
ID and name.

### Task 8 - First state

File: 8-model_state_fetch_first.py

Retrieves only the first State object ordered by state ID
using SQLAlchemy. Prints Nothing if the table is empty.

### Task 9 - Contains a

File: 9-model_state_filter_a.py

Retrieves State objects whose names contain the letter a
using SQLAlchemy filtering, ordered by ascending state ID.

### Task 10 - Get a state

File: 10-model_state_my_get.py

Retrieves the ID of a State object by its name using
SQLAlchemy parameterized filtering to prevent SQL injection.
Prints Not found when no matching state exists.

### Task 11 - Add a new state

File: 11-model_state_insert.py

Creates a new State object named Louisiana using SQLAlchemy,
commits it to the database, and prints its assigned ID.

### Task 12 - Update a state

File: 12-model_state_update_id_2.py

Updates the State object with ID 2 to New Mexico using
SQLAlchemy and commits the change to the database.

### Task 13 - Delete states

File: 13-model_state_delete_a.py

Deletes all State objects whose names contain the letter a
using SQLAlchemy and commits the deletions to the database.

### Task 14 - Cities in state

Files: model_city.py, 14-model_city_fetch_by_state.py

Defines a City model with a foreign key referencing states.id.
Uses SQLAlchemy ORM joins to display cities with their state
names, ordered by ascending city ID.

### Task 15 - City relationship

Files: relationship_state.py, relationship_city.py,
100-relationship_states_cities.py

Defines a bidirectional one-to-many relationship between State
and City models with automatic cascade deletion. Creates the
database tables and inserts California and San Francisco
using the State.cities relationship.

### Task 16 - List relationship

File: 101-relationship_states_cities_list.py

Lists all states and their associated cities using SQLAlchemy
joined eager loading in a single SELECT query. States and
cities are displayed in ascending ID order using the
State.cities relationship.

### Task 17 - From city

File: 102-relationship_cities_states_list.py

Lists all cities and their corresponding state names using
the City.state relationship in a single SELECT query.
Results are ordered by ascending city ID. Both directions
of the ORM relationship support joined eager loading.
