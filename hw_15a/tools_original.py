from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Tool(Base):
    __tablename__ = "tools"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    uses: Mapped[int]
    note: Mapped[str]


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add(Tool(name="Drill", uses=0))
    session.add(Tool(name="Ladder", uses=0))
    session.commit()

with Session(engine) as session:
    drill = session.get(Tool, "Drill")
    drill.uses += 1
    session.commit()
    print(drill.name, drill.uses)

with Session(engine) as session:
    ladder = session.get(Tool, 2)
    ladder.note = "Left rail is bent"

with Session(engine) as session:
    print(session.get(Tool, 2).note)
