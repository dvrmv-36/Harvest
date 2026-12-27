from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///harvest.db"
Base = declarative_base()

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    feed_type = Column(String(30), nullable=False)
    year = Column(Integer, nullable=False)
    herd_size = Column(Integer, nullable=False)
    days = Column(Integer, nullable=False)
    norm = Column(Float, nullable=False)
    need = Column(Float, nullable=False)
    calculation_mode = Column(String(20), nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)


def init_db():
    Base.metadata.create_all(bind=engine)


def save_record(**kwargs):
    with SessionLocal() as session:
        record = Record(**kwargs)
        session.add(record)
        session.commit()
        session.refresh(record)
        return record.id


def get_records(feed_type=None, year=None):
    with SessionLocal() as session:
        query = session.query(Record)
        if feed_type and feed_type != "Все виды кормов":
            query = query.filter(Record.feed_type == feed_type)
        if year is not None:
            query = query.filter(Record.year == year)
        return query.order_by(Record.year, Record.id).all()
