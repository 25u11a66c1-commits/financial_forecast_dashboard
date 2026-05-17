from io import BytesIO


def token(client):
    response = client.post(
        "/api/v1/auth/login", json={"username": "demo@hotel.ai", "password": "demo123"}
    )
    assert response.status_code == 200
    return response.json()["access_token"]


def test_upload_and_summary(client):
    auth = {"Authorization": f"Bearer {token(client)}"}
    csv = (
        b"date,category,revenue,expenses,room_revenue\n"
        b"2025-01-01,Room Revenue,1000,400,1000\n"
        b"2025-01-02,F&B,300,180,0\n"
    )
    response = client.post(
        "/api/v1/upload",
        headers=auth,
        files={"file": ("sample.csv", BytesIO(csv), "text/csv")},
    )
    assert response.status_code == 200
    summary = client.get("/api/v1/dashboard/summary?horizon=30", headers=auth)
    assert summary.status_code == 200
    assert summary.json()["total_revenue"] == 1300
