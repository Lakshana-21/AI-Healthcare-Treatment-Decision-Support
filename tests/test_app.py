from app import app, FEATURES, model


def test_homepage_loads():
    app.config.update(TESTING=True)
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"CareInsight" in response.data
    assert b"Symptom pattern explorer" in response.data


def test_form_submission_returns_safe_model_output():
    app.config.update(TESTING=True)
    client = app.test_client()
    response = client.post("/", data={"fever": "on", "cough": "on"})
    assert response.status_code == 200
    assert b"MODEL OUTPUT" in response.data
    assert b"classroom demonstration" in response.data
    assert b"not a diagnosis" in response.data


def test_model_has_expected_features_and_classes():
    assert list(FEATURES) == ["fever", "cough", "fatigue", "headache"]
    assert len(model.classes_) == 4


def test_empty_symptom_submission_is_handled():
    app.config.update(TESTING=True)
    client = app.test_client()
    response = client.post("/", data={})
    assert response.status_code == 200
    assert b"MODEL OUTPUT" in response.data
