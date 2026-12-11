# Predicted: "deleted", with Meadow and Glade left behind. Actually: IntegrityError and all
# five runs remain, because SQLAlchemy first tries to set the runs' lift_id to NULL.
from sqlalchemy import ForeignKey, create_engine, select
from sqlalchemy.exc import IntegrityError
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
    chair = session.scalars(select(Lift).where(Lift.name == "Chair 2")).one()
    session.delete(chair)
    try:
        session.commit()
        print("deleted")
    except IntegrityError:
        session.rollback()
        print("IntegrityError")

with Session(engine) as session:
    print(list(session.scalars(select(Run.name).order_by(Run.name))))
