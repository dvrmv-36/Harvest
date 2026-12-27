from database import Record


def test_record_is_saved_to_database(test_session):
    record = Record(
        feed_type="Силос",
        year=2026,
        herd_size=20,
        days=10,
        norm=20.0,
        need=4000.0,
        calculation_mode="Плановый",
    )
    test_session.add(record)
    test_session.commit()

    saved = test_session.query(Record).one()
    assert saved.id is not None
    assert saved.feed_type == "Силос"
    assert saved.need == 4000.0
