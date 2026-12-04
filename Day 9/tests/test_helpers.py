from bot import is_owner, make_booking_message


def test_owner_chat_id_is_checked_exactly():
    assert is_owner(12345) is False


def test_booking_message_does_not_claim_confirmation():
    message = make_booking_message({
        "customer_name": "Ravi",
        "guests": 4,
        "date": "24 December",
        "time": "7 PM",
        "notes": "",
    })
    assert "Ravi" in message
    assert "No table is confirmed" in message
