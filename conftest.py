import pytest

from api import User


@pytest.fixture
def delete_user():

    token_user = []

    yield token_user

    for courier_id in token_user:
        User.delete_user(token_user)