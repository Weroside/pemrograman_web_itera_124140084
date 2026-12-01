from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Penulis(Base):
    __tablename__ = "penulis"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(100))
    buku: Mapped[list["Buku"]] = relationship(back_populates="penulis")


class Buku(Base):
    __tablename__ = "buku"

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(200))
    penulis_id: Mapped[int] = mapped_column(ForeignKey("penulis.id"), index=True)
    penulis: Mapped[Penulis] = relationship(back_populates="buku")
