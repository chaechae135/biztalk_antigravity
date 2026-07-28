import sys
import os
from fastapi.testclient import TestClient

# root 디렉터리를 sys.path에 추가
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    print("Health Check Response:", response.status_code, response.json())
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_convert_boss():
    payload = {
        "text": "이거 언제까지 완료돼? 빨리 좀 해줘.",
        "target_audience": "boss"
    }
    response = client.post("/api/convert", json=payload)
    print("\n--- Boss Tone Conversion ---")
    print("Status:", response.status_code)
    print("Response:", response.json())
    assert response.status_code == 200
    data = response.json()
    assert "converted_text" in data
    assert len(data["converted_text"]) > 0

def test_convert_colleague():
    payload = {
        "text": "지난번 보내준 자료 확인했고 추가로 필요한 부분 정리해서 알려줄게.",
        "target_audience": "colleague"
    }
    response = client.post("/api/convert", json=payload)
    print("\n--- Colleague Tone Conversion ---")
    print("Status:", response.status_code)
    print("Response:", response.json())
    assert response.status_code == 200

def test_convert_client():
    payload = {
        "text": "요청하신 자료 첨부합니다. 검토 부탁드려요.",
        "target_audience": "client"
    }
    response = client.post("/api/convert", json=payload)
    print("\n--- Client Tone Conversion ---")
    print("Status:", response.status_code)
    print("Response:", response.json())
    assert response.status_code == 200

def test_convert_team():
    payload = {
        "text": "오늘 회의 3시에 진행합니다. 다들 참석해주세요.",
        "target_audience": "team"
    }
    response = client.post("/api/convert", json=payload)
    print("\n--- Team Tone Conversion ---")
    print("Status:", response.status_code)
    print("Response:", response.json())
    assert response.status_code == 200

def test_convert_invalid_audience():
    payload = {
        "text": "안녕하세요",
        "target_audience": "unknown_audience"
    }
    response = client.post("/api/convert", json=payload)
    print("\n--- Invalid Audience ---")
    print("Status:", response.status_code)
    print("Response:", response.json())
    assert response.status_code == 400

if __name__ == "__main__":
    test_health()
    test_convert_boss()
    test_convert_colleague()
    test_convert_client()
    test_convert_team()
    test_convert_invalid_audience()
    print("\n[SUCCESS] Convert API ALL TESTS PASSED!")
