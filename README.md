# To-Do List Manager

A simple console-based **To-Do List Manager** developed in Python using
Object-Oriented Programming (OOP). The application allows users to
create, view, search, update, delete, and complete tasks.

## Features

-   Add a new task
-   Automatically generate task IDs
-   View all tasks
-   Search for a task by ID
-   Update an existing task
-   Delete a task
-   Mark a task as completed
-   Track task status
-   Menu-driven console interface

## Technologies Used

-   Python 3
-   Object-Oriented Programming
-   Lists
-   Functions and Methods
-   Loops
-   Conditional Statements
-   User Input

## Classes

### `Task`

Represents an individual task with:

-   Task ID
-   Title
-   Description
-   Status

A newly created task has the default status:

``` text
Pending
```

The `mark_completed()` method changes the task status to:

``` text
Completed
```

### `TodoManager`

Manages the task collection and provides operations to:

-   Add tasks
-   View tasks
-   Search tasks
-   Update tasks
-   Delete tasks
-   Mark tasks as completed

## How to Run

Make sure Python 3 is installed.

``` bash
python todo_list.py
```

The application provides the following menu:

``` text
1. Add Task
2. View Task
3. Search Task
4. Update Task
5. Delete Task
6. Mark Complete
7. Exit
```

## Project Structure

``` text
todo-list-manager-python/
│
├── todo_list.py
└── README.md
```

## Concepts Practiced

This project demonstrates:

-   Classes and objects
-   Constructors
-   Instance attributes
-   Instance methods
-   Object-oriented design
-   List-based data management
-   CRUD operations
-   Menu-driven programming
-   Searching objects by ID
-   Updating object attributes
-   Managing object state

## Current Data Storage

Tasks are stored in the application's memory while the program is
running.

The current implementation does **not** persist tasks to a file or
database.

## Future Improvements

Possible enhancements:

-   Save tasks to JSON
-   Add task priorities
-   Add due dates
-   Add categories
-   Add task filtering
-   Add sorting
-   Add persistent storage using SQLite
-   Add input validation
-   Add unit tests
-   Add a graphical user interface

## Author

**Avinash Bankur**
