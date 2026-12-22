def make_room(client):
    response = client.post("/rooms", json={
        "name": "Lab A", "capacity": 25, "location": "Building 1"
    })
    assert response.status_code == 201
    return response.json()["id"]

def booking_payload(room_id, start, end):
    return {
        "room_id": room_id,
        "booked_by": "Test Student",
        "purpose": "Project meeting",
        "start_at": start,
        "end_at": end,
    }

def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}

def test_create_and_list_room(client):
    make_room(client)
    response = client.get("/rooms")
    assert response.status_code == 200
    assert len(response.json()) == 1

def test_booking_is_created(client):
    room_id = make_room(client)
    response = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T10:00:00", "2027-01-10T11:00:00"
    ))
    assert response.status_code == 201
    assert response.json()["status"] == "confirmed"

def test_overlapping_booking_is_rejected(client):
    room_id = make_room(client)
    first = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T10:00:00", "2027-01-10T11:00:00"
    ))
    second = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T10:30:00", "2027-01-10T11:30:00"
    ))
    assert first.status_code == 201
    assert second.status_code == 409

def test_adjacent_bookings_are_allowed(client):
    room_id = make_room(client)
    client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T10:00:00", "2027-01-10T11:00:00"
    ))
    response = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T11:00:00", "2027-01-10T12:00:00"
    ))
    assert response.status_code == 201

def test_cancelled_booking_does_not_block_room(client):
    room_id = make_room(client)
    first = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T10:00:00", "2027-01-10T11:00:00"
    )).json()
    client.patch(f"/bookings/{first['id']}/cancel")
    response = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T10:30:00", "2027-01-10T11:30:00"
    ))
    assert response.status_code == 201

def test_unknown_room_returns_404(client):
    response = client.post("/bookings", json=booking_payload(
        999, "2027-01-10T10:00:00", "2027-01-10T11:00:00"
    ))
    assert response.status_code == 404

def test_invalid_time_range_returns_422(client):
    room_id = make_room(client)
    response = client.post("/bookings", json=booking_payload(
        room_id, "2027-01-10T11:00:00", "2027-01-10T10:00:00"
    ))
    assert response.status_code == 422
