from sqlalchemy import BigInteger, Boolean, Column, DateTime, Integer, SmallInteger, String, Text

from .database import Base


class User(Base):
    __tablename__ = "user"
    __table_args__ = {"quote": True}

    user_id = Column(BigInteger, primary_key=True, autoincrement=True)
    account = Column(String(50))
    name = Column(String(50))
    password = Column(String(64))
    gender = Column(SmallInteger, default=0)
    user_rank = Column(Integer, default=0)
    phone = Column(String(20))
    email = Column(String(100))
    info = Column(Text)
    avatar = Column(String(500))
    point = Column(Integer, default=0)
    create_date = Column(DateTime)
    update_date = Column(DateTime)


class Directory(Base):
    __tablename__ = "directory"

    directory_id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    name = Column(String(50))
    is_recycle = Column(Boolean, default=False)
    create_date = Column(DateTime)
    update_date = Column(DateTime)


class Document(Base):
    __tablename__ = "document"

    document_id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    directory_id = Column(BigInteger)
    data = Column(Text)
    name = Column(String(255))
    size = Column(BigInteger)
    label = Column(String(100))
    is_cooperation = Column(Boolean, default=False)
    is_collection = Column(Boolean, default=False)
    is_recycle = Column(Boolean, default=False)
    create_date = Column(DateTime)
    update_date = Column(DateTime)
