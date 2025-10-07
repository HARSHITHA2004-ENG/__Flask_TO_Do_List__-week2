
Flask To-Do List App

A simple web-based To-Do List application built with **Python and Flask. Users can **add tasks, delete tasks, and manage their list dynamically using session storage.
 Features

* Add tasks to the to-do list.
* Delete individual tasks.
* Session-based task storage (no database required).
* Clean and responsive UI with HTML, CSS, and Jinja2 templates.
* Fully functional with Python Flask backend.
Technologies Used

* Python 3
* Flask
* HTML / CSS
* Jinja2 Templates
* Session Management
 Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/repo-name.git
cd repo-name
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install Flask
```

## Usage

1. Run the Flask app:

```bash
python app.py
```

2. Open your browser and navigate to:
http://127.0.0.1:5000

3. Start adding tasks and managing your to-do list.


Folder Structure
Flask-ToDo-App/
│
├── app.py             # Main Flask application
├── templates/
│   └── index.html     # HTML template for the app
└── README.md
```

 Notes

* Tasks are stored in session, so they are temporary and will reset when the browser is closed.
* Designed as a learning project to practice Flask, routing, templates, and session management.

## License

This project is open source and free to use.

