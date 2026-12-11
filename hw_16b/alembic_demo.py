"""Replay the Alembic exercise in a throwaway folder and print what each step says."""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

MODELS = '''from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
'''

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)

    def run(*command: str) -> None:
        done = subprocess.run(command, cwd=root, capture_output=True, text=True)
        lines = (done.stdout + done.stderr).replace(folder, "<scratch>").splitlines()
        # keep the lines that say what happened; drop frames and plugin chatter
        noise = (" ", "\t", "Traceback", "[SQL", "(Back", ")", "]", "CREATE", "INFO  [alembic.runtime")
        keep = [x for x in lines if x and not x.startswith(noise)]
        shown = ["python" if part == sys.executable else part for part in command]
        print(f"$ {' '.join(shown)}  -> exit {done.returncode}")
        for line in keep[-2:]:
            print("  " + line)

    def edit(path: str, old: str, new: str) -> None:
        text = (root / path).read_text()
        assert old in text, old
        (root / path).write_text(text.replace(old, new))

    def database(name: str) -> None:
        text = (root / "alembic.ini").read_text()
        text = re.sub(r"(?m)^sqlalchemy\.url = .*$", f"sqlalchemy.url = sqlite:///{name}", text)
        (root / "alembic.ini").write_text(text)

    (root / "models.py").write_text(MODELS)
    run("alembic", "init", "migrations")
    database("first.db")

    print("# target_metadata still None:")
    run("alembic", "revision", "--autogenerate", "-m", "baseline")

    edit("migrations/env.py", "target_metadata = None",
         "from models import Base\ntarget_metadata = Base.metadata")
    run("alembic", "revision", "--autogenerate", "-m", "baseline", "--rev-id", "0001")
    run("alembic", "upgrade", "head")

    (root / "models.py").write_text(MODELS + "    body: Mapped[str | None]\n")
    run("alembic", "revision", "--autogenerate", "-m", "add body", "--rev-id", "0002")
    revision = next((root / "migrations" / "versions").glob("0002_*.py")).read_text()
    print("# upgrade() of the second revision:")
    print(revision[revision.index("def upgrade"):revision.index("def downgrade")].rstrip())
    run("alembic", "upgrade", "head")
    run("alembic", "current")
    run("alembic", "check")

    print("# second database, built by create_all with no history:")
    run(sys.executable, "-c",
        "from sqlalchemy import create_engine; from models import Base;"
        "Base.metadata.create_all(create_engine('sqlite:///second.db'))")
    database("second.db")
    run("alembic", "upgrade", "head")
    run("alembic", "stamp", "head")
    run("alembic", "upgrade", "head")
    run("alembic", "current")
