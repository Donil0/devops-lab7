import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete

if os.getenv("DB_NAME") != "devops_lab7_test":
    raise RuntimeError("Требуется тестовая база данных")

from user_backend.__main__ import app
from user_backend.db import Database
from user_backend.db.session import engine
from user_backend.models.base import Base
from user_backend.models.user import User


@pytest.fixture(scope="session")
def prepare_database():
    Base.metadata.create_all(engine)


@pytest.fixture
def client(prepare_database):
    with engine.begin() as connection:
        connection.execute(delete(User))

    with TestClient(app) as test_client:
        yield test_client

    with engine.begin() as connection:
        connection.execute(delete(User))


@pytest.fixture
def existing_user(client):
    with Database() as db:
        user = User(name="Ivan Ivanov", age=25, male=True)
        db.add(user)
        db.flush()

        return {
            "id": user.id,
            "name": user.name,
            "age": user.age,
            "male": user.male,
        }