from decimal import Decimal

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Numeric, CheckConstraint, ForeignKey


class Base(DeclarativeBase):
    pass


class PrimaryKey:
    id: Mapped[int] = mapped_column(primary_key=True)


class Product(Base, PrimaryKey):
    __tablename__ = "products"

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)


class Stock(Base):
    __tablename__ = "stocks"
    __table_args__ = (
        CheckConstraint("on_hand >= 0", "ck_stock_on_hand"),
        CheckConstraint(
            "reserved >= 0 AND reserved <= on_hand",
            name="ck_stock_reserved",
        )
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        primary_key=True
    )
    on_hand: Mapped[int] = mapped_column(default=0)
    reserved: Mapped[int] = mapped_column(default=0)

    @property
    def available(self) -> int:
        return self.on_hand - self.reserved