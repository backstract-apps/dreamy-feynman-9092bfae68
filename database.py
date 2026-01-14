

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b0ed50bc41254d46a7a1e4ead6777445-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjgzOTIyMjcsInAiOnsicm9hIjp7Im5zIjpbIjJmOWM2YzM3LTcwYzItNGNjOS05NDFlLTU4OWJkMGZhZTBkYyJdfSwicnciOnsibnMiOlsiMmY5YzZjMzctNzBjMi00Y2M5LTk0MWUtNTg5YmQwZmFlMGRjIl19fSwicmlkIjoiYWQwYjJjNTUtM2Y3NC00NjBmLThkNTQtZjk4M2U4OTkwNGUzIn0.frzChunJ8CyYunEK14fa3btt0v1lQd3UKEODwyP7d7xXLA5X9B9esfz8dEFon9oXfAbS0IOz-CnanzIP04aqBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

