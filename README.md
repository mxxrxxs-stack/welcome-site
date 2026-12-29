# Welcome Site# Welcome Site

A simple React page that displays a greeting stored in PostgreSQL.
Vite forwards `/api/greeting` to FastAPI, which reads the greeting from the database.

## Run locally

Use Ubuntu in WSL with PostgreSQL running, Python 3.14 with `venv` available,
and Node.js 22.12 or newer in the Node 22 series.

### 1. Set up PostgreSQL

On a fresh PostgreSQL installation, open the administrator console with
`sudo -u postgres psql`, then run:

```sql
CREATE USER welcome_app;
\password welcome_app
CREATE DATABASE welcome_db OWNER welcome_app;
\q
```

Choose a local database password when prompted. Run
`psql -h 127.0.0.1 -U welcome_app -d welcome_db` and enter that password.
Then run:

```sql
CREATE TABLE greetings (
    id integer PRIMARY KEY,
    message text NOT NULL
);

INSERT INTO greetings (id, message) VALUES (1, 'Welcome');
\q
```

### 2. Start FastAPI

From the repo root, run:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
read -r -s -p "Database password: " WELCOME_DB_PASSWORD
echo
export WELCOME_DB_PASSWORD
python -m uvicorn main:app --reload
```

Enter the `welcome_app` password when prompted. Leave this terminal running.

### 3. Start React with Vite

In a second Ubuntu terminal, from the repo root, run:

```bash
cd fronted
npm ci
npm run dev
```

Open the URL shown after `Local:` (usually http://localhost:5173/).
The page should display **Welcome**.

A simple React page that displays a greeting stored in PostgreSQL.
Vite forwards `/api/greeting` to FastAPI, which reads the greeting from the database.

## Run locally

Use Ubuntu in WSL with PostgreSQL running, Python 3.14 with `venv` available,
and Node.js 22.12 or newer in the Node 22 series.

### 1. Set up PostgreSQL

On a fresh PostgreSQL installation, open the administrator console with
`sudo -u postgres psql`, then run:

```sql
CREATE USER welcome_app;
\password welcome_app
CREATE DATABASE welcome_db OWNER welcome_app;
\q
```

Choose a local database password when prompted. Run
`psql -h 127.0.0.1 -U welcome_app -d welcome_db` and enter that password.
Then run:

```sql
CREATE TABLE greetings (
    id integer PRIMARY KEY,
    message text NOT NULL
);

INSERT INTO greetings (id, message) VALUES (1, 'Welcome');
\q
```

### 2. Start FastAPI

From the repo root, run:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
read -r -s -p "Database password: " WELCOME_DB_PASSWORD
echo
export WELCOME_DB_PASSWORD
python -m uvicorn main:app --reload
```

Enter the `welcome_app` password when prompted. Leave this terminal running.

### 3. Start React with Vite

In a second Ubuntu terminal, from the repo root, run:

```bash
cd fronted
npm ci
npm run dev
```

Open the URL shown after `Local:` (usually http://localhost:5173/).
The page should display **Welcome**.
