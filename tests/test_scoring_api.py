import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.main import app
from backend.database.connection import get_db
from backend.database.models import Base, Lead


@pytest.fixture
def test_environment():
    # Independent in-memory SQLite database
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    client = TestClient(app)

    try:
        yield client, TestingSessionLocal
    finally:
        app.dependency_overrides.pop(get_db, None)
        Base.metadata.drop_all(bind=test_engine)
        test_engine.dispose()


def create_test_lead(session_factory):
    with session_factory() as db:
        lead = Lead(
            company_name="Northstar AI Solutions",
            contact_name="Alex Morgan",
            email="alex@northstar.test",
            website="https://northstar.test",
            industry="Artificial Intelligence",
            company_size="51-200",
            status="new",
            source="synthetic_dataset",
        )
        db.add(lead)
        db.commit()
        db.refresh(lead)
        return lead.id


def test_score_existing_lead(test_environment):
    client, session_factory = test_environment
    lead_id = create_test_lead(session_factory)

    response = client.post(
        f"/api/v1/leads/{lead_id}/score"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["score"] == 100
    assert data["category"] == "high"
    assert data["score_breakdown"]["industry_fit"] == 30
    assert data["score_breakdown"]["company_size_fit"] == 25
    assert data["reasons"]
    assert data["recommended_action"]


def test_score_nonexistent_lead(test_environment):
    client, _ = test_environment

    response = client.post("/api/v1/leads/9999/score")

    assert response.status_code == 404
    assert response.json()["detail"] == "Lead not found"


def test_scoring_does_not_modify_lead(test_environment):
    client, session_factory = test_environment
    lead_id = create_test_lead(session_factory)

    with session_factory() as db:
        original = db.get(Lead, lead_id)
        original_values = {
            "company_name": original.company_name,
            "email": original.email,
            "industry": original.industry,
            "status": original.status,
        }

    response = client.post(
        f"/api/v1/leads/{lead_id}/score"
    )

    assert response.status_code == 200

    with session_factory() as db:
        updated = db.get(Lead, lead_id)

        assert updated.company_name == original_values["company_name"]
        assert updated.email == original_values["email"]
        assert updated.industry == original_values["industry"]
        assert updated.status == original_values["status"]
