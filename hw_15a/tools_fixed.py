from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Tool(Base):
    __tablename__ = "tools"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    uses: Mapped[int]
    # Rule: Mapped[str] is NOT NULL; a column that may be empty is Mapped[str | None].
    note: Mapped[str | None]


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add(Tool(name="Drill", uses=0))
    session.add(Tool(name="Ladder", uses=0))
    session.commit()

with Session(engine) as session:
    # Rule: session.get looks up by primary key, not by name.
    drill = session.get(Tool, 1)
    drill.uses += 1
    session.commit()
    print(drill.name, drill.uses)

with Session(engine) as session:
    ladder = session.get(Tool, 2)
    ladder.note = "Left rail is bent"
    # Rule: nothing is saved until the session commits.
    session.commit()

with Session(engine) as session:
    print(session.get(Tool, 2).note)
