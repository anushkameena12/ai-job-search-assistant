from app.core import database


from app.core import database


def test_get_db_closes_session(monkeypatch):

    class FakeSession:
        closed = False

        def close(self):
            self.closed = True

    fake_session = FakeSession()

    # Replace SessionLocal with a function returning our fake session
    monkeypatch.setattr(
        database,
        "SessionLocal",
        lambda: fake_session
    )

    # Create the generator
    db_generator = database.get_db()

    # Get the session
    db = next(db_generator)

    # Verify the correct session was provided
    assert db is fake_session

    # Close the generator to trigger the finally block
    db_generator.close()

    # Verify that the session was closed
    assert fake_session.closed is True
