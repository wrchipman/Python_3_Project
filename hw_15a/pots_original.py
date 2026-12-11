from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Pot(Base):
    __tablename__ = "pots"
    id: Mapped[int] = mapped_column(primary_key=True)
    plant: Mapped[str]
    height_cm: Mapped[int]
    label: Mapped[str | None]


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    basil = Pot(plant="Basil", height_cm=12)
    print(basil.id)
    print(basil.label)
    session.add(basil)
    session.add(Pot(plant="Mint", height_cm=20))
    session.commit()
    print(basil.id)
    basil.height_cm = 15
    mint = session.get(Pot, 2)
    mint.height_cm += 5
    session.commit()
    print(session.get(Pot, 1).height_cm)
    print(session.get(Pot, 2).height_cm)
    print(session.get(Pot, 3))

with Session(engine) as session:
    session.add(Pot(plant="Sage", height_cm=8))

with Session(engine) as session:
    print(session.get(Pot, 3))
    sage = session.get(Pot, 1)
    session.delete(sage)
    session.commit()
    print(session.get(Pot, 1))
