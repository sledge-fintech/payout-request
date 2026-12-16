def test_ticket():
    from payout_request.ticket import open_ticket
    assert open_ticket() == "request.txt"
