# Test getting all events.
def test_get_all_events(client):
    # Send a request to get all events.
    response = client.get("/events")

    # Check if the request was successful.
    assert response.status_code == 200

    # Check if the event list is empty.
    assert response.json() == []


# Test the home page.
def test_home(client):
    # Send a request to the home page.
    response = client.get("/")

    # Check if the request was successful.
    assert response.status_code == 200

    # Check if the welcome message is correct.
    assert response.json()["message"] == "Welcome to Event Management API"

# Test creating a new event.
def test_create_event(client, admin_token):
    # Add sample event information.
    event_data = {
        "name": "Python Workshop",
        "description": "Learn Python Backend Development",
        "location": "Yangon",
        "event_date": "2027-01-15T10:00:00",
        "capacity": 50
    }

    # Send the admin JWT token.
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }

    # Send a request to create the event.
    response = client.post("/events", json=event_data, headers=headers)

    # Check if the event was created successfully.
    assert response.status_code == 200

    # Check if the event name is correct.
    assert response.json()["name"] == "Python Workshop"

    # Check if the event capacity is correct.
    assert response.json()["capacity"] == 50    