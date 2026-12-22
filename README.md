# System_Status

A self-hosted system management tool for tracking system status and notifying others through a Discord bot. MySQL stores the system information.

## Getting Started

### Requirements

- Python 3.13
- A running MariaDB/MySQL server and database

### Install

From the project directory, create and activate the virtual environment:

```bash
python3.13 -m venv .venv313
source .venv313/bin/activate
```

Install the project and dependencies:

```bash
python -m pip install -e .
```

Keep `.env` local and do not commit database credentials.

Run the application:

```bash
python -m system_status
```

The check runs `SELECT 1` and reports whether the connection succeeded. The database must already exist; this starter does not create or modify database tables.

## Configuration

| Variable | Description | Default |
| --- | --- | --- |
| `MYSQL_HOST` | MySQL server hostname | `localhost` |
| `MYSQL_PORT` | MySQL server port | `3306` |
| `MYSQL_USER` | MySQL username | Required |
| `MYSQL_PASSWORD` | MySQL password | Empty |
| `MYSQL_DATABASE` | Database name | Required |
