# DevTrack — Engineering Issue Tracker API

DevTrack is a lightweight Django backend API for tracking engineering bugs, priorities, and statuses. It models data using Python OOP (`BaseEntity`, `Reporter`, `Issue`, and priority subclasses) and persists records in JSON files.

---

## How to Run the Project

1. **Clone the repository**
   ```bash
   git clone https://github.com/SRINATH-GITHU/-DevTrack.git
   cd devtrack
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Start the development server**
   ```bash
   python manage.py runserver
   ```
   The API will be available at `http://127.0.0.1:8000/api/`.

---

## API Endpoints

### Reporters
* **`POST /api/reporters/`** — Creates a new reporter (`id`, `name`, `email`, `team`), validates the input, and saves it to `reporters.json`. Returns `201 Created` on success or `400 Bad Request` on validation failure.
* **`GET /api/reporters/`** — Returns a JSON list of all stored reporters (`200 OK`).
* **`GET /api/reporters/?id=1`** — Returns the single reporter matching the given `id` (`200 OK`), or `404 Not Found` if no match exists.

### Issues
* **`POST /api/issues/`** — Creates a new issue (`id`, `title`, `description`, `status`, `priority`, `reporter_id`). Instantiates `CriticalIssue`, `LowPriorityIssue`, or `Issue` based on priority, validates fields, saves to `issues.json`, and returns the record with a priority-specific `message` (`201 Created`), or `400 Bad Request` on validation failure.
* **`GET /api/issues/`** — Returns a JSON list of all stored issues (`200 OK`).
* **`GET /api/issues/?id=1`** — Returns the single issue matching the given `id` (`200 OK`), or `404 Not Found` if no match exists.
* **`GET /api/issues/?status=open`** — Returns all issues filtered by the given `status` (`open`, `in_progress`, `resolved`, or `closed`).

---

## Design Decision

**Separating OOP domain models from Django views using an abstract `BaseEntity` class:**  
All validation rules (`validate()`), serialization (`to_dict()`), and priority-specific messaging (`describe()`) are kept in `issues/models.py` rather than `issues/views.py`. Having `Reporter` and `Issue` inherit from `BaseEntity` guarantees every entity implements its own validation while sharing a single reusable `to_dict()` serializer. Using subclasses (`CriticalIssue`, `LowPriorityIssue`) to override `describe()` keeps priority behavior cleanly encapsulated in the model layer, leaving `views.py` focused solely on HTTP routing, JSON file I/O, and status codes.

---

## Postman Test Screenshots

### Success (`201 Created` — `POST /api/issues/`)
![POST Issue Success](screenshots/post_issue_success.png)

### Failure (`400 Bad Request` — Validation Error)
![POST Issue Validation Failure](screenshots/post_issue_failure.png)
