from sqlalchemy import ForeignKey, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Cafe(Base):
    __tablename__ = "cafes"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    games: Mapped[list["Game"]] = relationship(back_populates="cafe")


class Game(Base):
    __tablename__ = "games"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    players: Mapped[int]
    cafe_id: Mapped[int] = mapped_column(ForeignKey("cafes.id"))
    cafe: Mapped["Cafe"] = relationship(back_populates="games")


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    rook = Cafe(name="Rook and Pawn")
    den = Cafe(name="Dice Den")
    Game(title="Azul", players=4, cafe=rook)
    Game(title="Catan", players=4, cafe=rook)
    Game(title="Patchwork", players=2, cafe=rook)
    Game(title="Chess", players=2, cafe=den)
    session.add_all([rook, den])
    session.commit()

with Session(engine) as session:
    big = session.execute(
        select(Game).where(Game.players >= 4).order_by(Game.title)
    ).all()
    for game in big:
        print(game.title)

with Session(engine) as session:
    stmt = select(Game.title).where(Cafe.name == "Rook and Pawn").order_by(Game.title)
    print(session.scalars(stmt).all())

with Session(engine) as session:
    cafe = session.get(Cafe, 1)
print(len(cafe.games))
