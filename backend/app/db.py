from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:postgres@localhost:25432/monitoring"

engine = create_engine(DATABASE_URL)
