# Personal Finance Dashboard

Track checking, savings and credit accounts and their transactions. Statements are
imported concurrently into a SQLite database, which you can query from the command
line or through a typed web API.

## Install

Needs Python 3.11 or newer. From a clone of the repository:

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -e .                # add ".[dev]" instead of "." for the test tools
```

### Docker

```bash
docker build -t dashboard .
docker run -d --name dashboard -p 8000:8000 \
  -v dashboard-data:/data \
  -e DASHBOARD_DB_PATH=/data/dashboard.db \
  -e DASHBOARD_API_KEY="choose-your-own" \
  dashboard
```

The database lives on the `dashboard-data` volume, so it outlives the container.

## Configuration

| Variable | Meaning |
| --- | --- |
| `DASHBOARD_DB_PATH` | Database file. Default `data/dashboard.db`. |
| `DASHBOARD_API_KEY` | Required for routes that write; sent in the `X-API-Key` header. |

## Command line

Start the server first: it creates the database tables.

```bash
export DASHBOARD_API_KEY="choose-your-own"   # PowerShell: $env:DASHBOARD_API_KEY="..."
dashboard serve
```

No command or route creates an account. In a second terminal, create one and print
its id (in a container, put `docker exec dashboard` in front):

```bash
python -c "from dashboard.account import Account; from dashboard.api.dependencies import get_account_repository as r; a = Account('Checking', 'checking', 100.0); r().add(a); print(a.id)"
```

Then, with that id:

```bash
dashboard import january.csv february.csv --account-id <id>
dashboard net-worth <id>
```

A statement is a CSV file with the header
`date,amount,category,account_name,description` and dates as `YYYY-MM-DD`.
`net-worth` shows the stored balances: later deposits and withdrawals are not saved to
the database. `python main.py` still runs the interactive menu.

## API

With the server running, the interactive documentation is at
<http://127.0.0.1:8000/docs>.

## Architecture

Layers, each depending only on the ones under it:

1. **Front ends** - `dashboard.cli`, `dashboard.api`, `main.py`.
2. **Application** - `Dashboard` and the import pipeline (`dashboard.importing`).
3. **Repository pattern** - `TransactionRepository` and `AccountRepository` are
   protocols in `dashboard.repository`. Callers depend on the protocols, so tests
   swap in in-memory versions.
4. **Persistence** - `dashboard.db`: SQLAlchemy models, mapping and the repository
   implementations. Alembic holds the schema migrations.

The domain classes (`Account`, `SavingsAccount`, `CreditAccount`, `Transaction`,
`Category`) know nothing about the database. `dashboard.clients` fetches exchange
rates and degrades to the native amount when the service is unreachable.

## Development

```bash
pip install -e ".[dev]"
pytest
mypy --strict src tests
ruff check .
```

## More

- [Security audit](docs/SECURITY_AUDIT.md)
- [Performance notes](docs/PERFORMANCE_NOTES.md)
- [Release checklist](docs/RELEASE_CHECKLIST.md)
