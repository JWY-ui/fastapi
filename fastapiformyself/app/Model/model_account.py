from sqlalchemy.orm import Mapped,mapped_column
from app.database import BaseModel
from sqlalchemy import  String



class Account(BaseModel):
    __tablename__ = "accounts"

    id:Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    username:Mapped[str]=mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    password:Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )

    token:Mapped[str]=mapped_column(
        String(255),
        default=""
    )

    refresh_token:Mapped[str]=mapped_column(
        String(255),
        default=""
    )

    avatar_url:Mapped[str|None]=mapped_column(
        String(255),
        nullable=True
    )

    bio:Mapped[str|None]=mapped_column(
        String(255),
        nullable=True
    )
