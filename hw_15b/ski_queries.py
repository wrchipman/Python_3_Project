from sqlalchemy import ForeignKey, create_engine, select
from sqlalchemy.exc import MultipleResultsFound
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

class Base(DeclarativeBase):
    pass

class Lift(Base):
    __tablename__ = "lifts"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    runs: Mapped[list["Run"]] = relationship(back_populates="lift")

class Run(Base):
    __tablename__ = "runs"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    length_m: Mapped[int]
    lift_id: Mapped[int] = mapped_column(ForeignKey("lifts.id"))
    lift: Mapped["Lift"] = relationship(back_populates="runs")


def runs_longer_than(session: Session, meters: int) -> list[str]:
    stmt = select(Run.name).where(Run.length_m > meters).order_by(Run.length_m.desc())
    return list(session.scalars(stmt))


def runs_served_by(session: Session, lift_name: str) -> list[str]:
    stmt = select(Run.name).join(Run.lift).where(Lift.name == lift_name).order_by(Run.name)
    return list(session.scalars(stmt))


def find_run(session: Session, name: str) -> Run | None:
    return session.scalars(select(Run).where(Run.name == name)).one_or_none()


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    gondola = Lift(name="Gondola")
    chair = Lift(name="Chair 2")
    Run(name="Ridge", length_m=2400, lift=gondola)
    Run(name="Bowl", length_m=1800, lift=gondola)
    Run(name="Glade", length_m=1200, lift=gondola)
    Run(name="Meadow", length_m=900, lift=chair)
    Run(name="Glade", length_m=1500, lift=chair)
    session.add_all([gondola, chair])
    session.commit()


with Session(engine) as session:
    print(runs_longer_than(session, 1500))
    print(runs_served_by(session, "Gondola"))
    ridge = find_run(session, "Ridge")
    print(ridge.name if ridge else None)
    print(find_run(session, "Nope"))
    try:
        find_run(session, "Glade")
    except MultipleResultsFound as exc:
        print(type(exc).__name__)
