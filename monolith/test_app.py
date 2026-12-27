from app import app

client = app.test_client()

def test_home():
    assert b"Chef-Knowledge" in client.get("/").data

def test_health():
    assert client.get("/health").status_code == 200

def test_empty_form():
    assert b"Please fill in every box" in client.post("/", data={}).data
