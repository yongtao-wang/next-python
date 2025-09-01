"""
Database setup script for both SQLite (development) and MySQL (production)
"""

import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()


def create_sqlite_database():
    """Create SQLite database for development"""
    database_url = "sqlite:///./test.db"
    engine = create_engine(database_url)

    # Import models to create tables
    from app.database import Base
    Base.metadata.create_all(bind=engine)

    print("✅ SQLite database created successfully")
    return engine


def create_mysql_database():
    """Create MySQL database for production"""
    # MySQL connection without database name
    mysql_url = os.getenv("MYSQL_URL", "mysql://username:password@localhost")
    database_name = os.getenv("DATABASE_NAME", "nextpython")

    try:
        # Connect to MySQL server
        engine = create_engine(mysql_url)

        with engine.connect() as connection:
            # Create database if it doesn't exist
            connection.execute(
                text(f"CREATE DATABASE IF NOT EXISTS {database_name}"))
            connection.commit()

        # Now connect to the specific database
        full_url = f"{mysql_url}/{database_name}"
        engine = create_engine(full_url)

        # Import models to create tables
        from app.database import Base
        Base.metadata.create_all(bind=engine)

        print(f"✅ MySQL database '{database_name}' created successfully")
        return engine

    except Exception as e:
        print(f"❌ Error creating MySQL database: {e}")
        print("📝 Make sure MySQL is running and credentials are correct")
        return None


if __name__ == "__main__":
    db_type = os.getenv("DB_TYPE", "sqlite").lower()

    if db_type == "mysql":
        create_mysql_database()
    else:
        create_sqlite_database()
