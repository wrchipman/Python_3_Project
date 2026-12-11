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
    # Predict: None - no id until the row is inserted
    print(basil.id)
    # Predict: None - an unset attribute reads as None
    print(basil.label)
    session.add(basil)
    session.add(Pot(plant="Mint", height_cm=20))
    session.commit()
    # Predict: 1 - assigned at flush/commit
    print(basil.id)
    basil.height_cm = 15
    mint = session.get(Pot, 2)
    mint.height_cm += 5
    session.commit()
    # Predict: 15
    print(session.get(Pot, 1).height_cm)
    # Predict: 25
    print(session.get(Pot, 2).height_cm)
    # Predict: None - there is no third pot
    print(session.get(Pot, 3))

with Session(engine) as session:
    session.add(Pot(plant="Sage", height_cm=8))

with Session(engine) as session:
    # Predict: None - Sage was added but never committed
    print(session.get(Pot, 3))
    sage = session.get(Pot, 1)
    session.delete(sage)
    session.commit()
    # Predict: None - the delete was committed
    print(session.get(Pot, 1))
