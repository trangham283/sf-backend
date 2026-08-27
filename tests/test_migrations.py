from sqlalchemy import create_engine, inspect, text

from app import database


def test_old_persistent_database_is_upgraded_to_head(tmp_path, monkeypatch):
    database_url = f"sqlite+pysqlite:///{tmp_path / 'contacts.db'}"
    migration_engine = create_engine(database_url)

    with migration_engine.begin() as connection:
        connection.execute(
            text(
                """
                CREATE TABLE contacts (
                    id INTEGER NOT NULL PRIMARY KEY,
                    first_name VARCHAR(100) NOT NULL,
                    last_name VARCHAR(100) NOT NULL,
                    email VARCHAR(320) NOT NULL,
                    phone VARCHAR(40),
                    company VARCHAR(200),
                    job_title VARCHAR(200),
                    address VARCHAR(300),
                    city VARCHAR(120),
                    state VARCHAR(120),
                    postal_code VARCHAR(20),
                    country VARCHAR(120),
                    notes TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
                    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL
                )
                """
            )
        )

    monkeypatch.setattr(database, "engine", migration_engine)
    monkeypatch.setattr(database.settings, "database_url", database_url)

    database._run_migrations()

    inspector = inspect(migration_engine)
    assert "alembic_version" in inspector.get_table_names()
    assert "photo_url" in {column["name"] for column in inspector.get_columns("contacts")}

    migration_engine.dispose()
