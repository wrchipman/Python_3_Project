from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Hike(Base):
    __tablename__ = "hikes"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    miles: Mapped[float]


def add_hike(session: Session, name: str, miles: float) -> int:
    hike = Hike(name=name, miles=miles)
    session.add(hike)
    session.commit()
    return hike.id


def change_miles(session: Session, hike_id: int, miles: float) -> bool:
    hike = session.get(Hike, hike_id)
    if hike is None:
        return False
    hike.miles = miles
    session.commit()
    return True


def remove_hike(session: Session, hike_id: int) -> bool:
    hike = session.get(Hike, hike_id)
    if hike is None:
        return False
    session.delete(hike)
    session.commit()
    return True


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    print(add_hike(session, "Ridge Loop", 4.5))
    print(add_hike(session, "Falls Trail", 2.0))
    print(change_miles(session, 1, 5.0))
    print(change_miles(session, 9, 1.0))
    print(remove_hike(session, 2))
    print(remove_hike(session, 2))
    kept = session.get(Hike, 1)
    assert kept is not None
    print(kept.miles, session.get(Hike, 2))
