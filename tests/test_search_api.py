from app import app
from jobfeed.feed import load, search

SAMPLE_JOBS = [
    {
        "id": "1",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "Pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1",
    },
    {
        "id": "2",
        "title": "Senior Data Analyst",
        "company": "Acme Labs",
        "city": "PUNE",
        "experience": "3-5 years",
        "posted_on": "2026-11-25",
        "url": "https://x/2",
    },
    {
        "id": "3",
        "title": "Business Analyst",
        "company": "Beta Corp",
        "city": "pune",
        "experience": "1-3 years",
        "posted_on": "2026-11-20",
        "url": "https://x/3",
    },
    {
        "id": "4",
        "title": "Backend Intern",
        "company": "Quanta AI",
        "city": "bangalore",
        "experience": "Internship",
        "posted_on": "2026-11-22",
        "url": "https://x/4",
    },
    {
        "id": "5",
        "title": "Backend Intern",
        "company": "Quanta AI",
        "city": "Bengaluru",
        "experience": "Internship",
        "posted_on": "2026-11-22",
        "url": "https://x/4?utm_source=feed",
    },
]


def test_search_filters_and_sorts_newest_first():
    res = search(SAMPLE_JOBS, city="Pune", role_contains="analyst")
    assert [j["id"] for j in res] == ["3", "1"]
    assert all(j["city"] == "Pune" for j in res)


def test_search_city_alias_and_fresher_toggle():
    bangalore_fresher = search(SAMPLE_JOBS, city="Bangalore")
    assert [j["id"] for j in bangalore_fresher] == ["4"]
    assert bangalore_fresher[0]["city"] == "Bengaluru"

    all_pune_analysts = search(SAMPLE_JOBS, city="pune", role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in all_pune_analysts] == ["2", "3", "1"]


def test_get_jobs_endpoint():
    client = app.test_client()
    resp = client.get("/jobs?city=Pune&q=analyst")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) > 0
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in data)


def test_get_jobs_endpoint_fresher_only_false():
    client = app.test_client()
    all_jobs = load("data/jobs.json")
    fresher_pune = search(all_jobs, city="Pune", role_contains="analyst", fresher_only=True)
    resp = client.get("/jobs?city=Pune&q=analyst&fresher_only=false")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data) >= len(fresher_pune)
