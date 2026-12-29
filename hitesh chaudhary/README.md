# YouTube Video Manager CLI (JSON & SQLite)

A Python command-line application to manage a personal list of YouTube videos with their titles and durations.  
This repository showcases the **step-by-step progression** of the same CRUD application—starting from **JSON file-based storage** (`youtube_manager.py`) and upgrading to **SQLite database persistence** (`youtube_video.py`).

---

## Project Evolution: From JSON to SQLite

To demonstrate practical growth in backend data handling and architecture, this project includes **two complete implementations**:

| Aspect | v1 — JSON Version (`youtube_manager.py`) | v2 — SQLite Version (`youtube_video.py`) |
|---|---|---|
| **Storage Engine** | Flat JSON file (`youtube.txt`) | Relational SQLite database (`youtube_videos.db`) |
| **Python Modules** | `json`, `os` (Standard Library) | `sqlite3` (Standard Library) |
| **Record Identification** | List position (`1`-based index) | Persistent `id INTEGER PRIMARY KEY` |
| **Schema Enforcement** | Python dictionary keys (`Name`, `Time`) | SQL table constraints (`TEXT NOT NULL`) |
| **Write Operations** | Rewrites the entire file on every change | Targeted `INSERT`, `UPDATE`, `DELETE` queries |
| **Query Safety** | Defensive JSON parsing & `ValueError` checks | Parameterized SQL queries (`?` placeholders) |

### Why the SQLite Upgrade Matters
- **No full-file rewrites:** Updating or deleting a single record modifies only that row instead of re-serializing the entire dataset.
- **Stable IDs:** Each video receives a unique primary key `id`, rather than relying on temporary list indices that shift after deletions.
- **Structured schema:** Enforces `NOT NULL` columns (`name`, `time`) at the database level.
- **Production habits:** Introduces SQL CRUD syntax, transaction commits (`conn.commit()`), and connection lifecycle management (`conn.close()`).

---

## Features

Both versions support full **CRUD** (Create, Read, Update, Delete) operations via an interactive CLI menu:

1. **List Videos** — Display all saved videos with their name and duration (and ID in SQLite).
2. **Add Video** — Add a new YouTube video with its title and duration.
3. **Update Video** — Edit an existing video's name and duration.
4. **Delete Video** — Remove a video from storage.
5. **Exit App** — Safely close the application (and commit/close the DB connection in v2).

---

## Project Structure

```text
.
├── youtube_manager.py   # v1: CLI app using JSON file storage (youtube.txt)
├── youtube.txt          # JSON data store created/updated by youtube_manager.py
├── youtube_video.py     # v2: CLI app using SQLite database (youtube_videos.db)
├── youtube_videos.db    # SQLite database auto-created on running youtube_video.py
└── README.md            # Project documentation
```

---

## Prerequisites

- **Python 3.10+** (required for `match`/`case` syntax in `youtube_manager.py`; `youtube_video.py` works on Python 3.x)
- **No external dependencies** — both versions use only Python's built-in standard library (`json`, `os`, `sqlite3`).

---

## How to Run

Clone the repository and navigate into the project folder:

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### Run v1 (JSON File Storage)
```bash
python youtube_manager.py
```

**Sample Menu:**
```text
 Youtube Manager | Choose an option
1. List all youtube videos
2. Add a youtube video
3. Update a youtube video details
4. Delete a youtube video
5. Exit the app
Enter your choice:
```

### Run v2 (SQLite Database Storage)
```bash
python youtube_video.py
```

**Sample Menu:**
```text
 Youtube manager app with DB
1. List Videos
2. Add Videos
3. Update Videos
4. Delete Videos
5. exit app
Enter your choice:
```

> **Note:** `youtube_videos.db` and the `videos` table are created automatically the first time `youtube_video.py` runs.

---

## Key Concepts Practiced

- **File Handling & Serialization:** Reading/writing JSON safely and handling `FileNotFoundError` and `json.JSONDecodeError`.
- **Relational Databases:** Designing a SQLite schema (`CREATE TABLE IF NOT EXISTS`) and writing parameterized SQL queries.
- **CLI Design & Control Flow:** Menu-driven loops, structural pattern matching (`match`/`case`), and user input validation.
- **Clean Refactoring:** Evolving an initial script-based storage model into a database-backed application.

---

## Future Improvements

- Search and filter videos by name or duration
- Add video URL / channel metadata and watch-status tracking
- Input validation in `youtube_video.py` for non-numeric IDs and missing records
- Export database records back to JSON/CSV
