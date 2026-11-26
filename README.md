# ESD Workshop: Build an MCP Server

A small MCP server for student schedules, backed by a Postgres database.

The server has three tools:

| Tool | What it does |
| --- | --- |
| `get_schedule(student_id)` | Shows a student's weekly classes |
| `add_class(student_id, class_name, day, time)` | Adds a class to a student's schedule |
| `remove_class(student_id, class_id)` | **Your task:** removes a class |

## What you need

Only [Docker Desktop](https://www.docker.com/products/docker-desktop/). Everything else runs in containers.

## Start everything

```bash
docker compose up --build
```

This starts three containers:

- `db`: Postgres with three students (Jennifer = 1, Nick = 2, Paul = 3)
- `server`: our MCP server on http://localhost:8000/mcp
- `inspector`: the MCP Inspector on http://localhost:6274

Stop everything with `Ctrl+C`.

## Connect the Inspector

1. Open http://localhost:6274.
2. The server URL `http://server:8000/mcp` is already filled in. Click **Connect**.
3. Go to **Tools** to see the list of tools.
4. Pick a tool, fill in the inputs and run it.

Try `get_schedule` with `student_id` = `1`.

## Your task: `remove_class`

Open `server.py` and find `remove_class`. It is registered as a tool, but it only returns `"not implemented yet"`.

Follow the TODO comments:

1. Check that the class belongs to the student. If it doesn't, raise a `ValueError`.
2. Delete the class.
3. Return a message saying which class was removed.

Tips:

- Look at `get_schedule` and `add_class` for examples.
- Use `get_schedule` to find a `class_id`.
- Always use `%s` placeholders in SQL, never put values into the query string yourself.

After changing `server.py`, restart with:

```bash
docker compose up --build
```

Then test your tool in the Inspector. Can you remove a class that belongs to another student?

Stuck? The solution is in `solutions/remove_class.py`.

## Reset the database

```bash
docker compose down -v
docker compose up --build
```
