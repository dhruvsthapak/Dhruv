from unittest.mock import patch

from app.services.connectors import ashby, greenhouse, lever


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self._payload


def test_greenhouse_parses_postings():
    payload = {
        "jobs": [
            {
                "id": 123,
                "title": "Marketing Manager",
                "absolute_url": "https://boards.greenhouse.io/acme/jobs/123",
                "location": {"name": "Remote"},
                "updated_at": "2026-06-01T00:00:00Z",
                "content": "<p>Run Meta Ads</p>",
            }
        ]
    }
    with patch("httpx.get", return_value=FakeResponse(payload)):
        postings = greenhouse.fetch("acme", "Acme")
    assert len(postings) == 1
    assert postings[0].source == "greenhouse"
    assert postings[0].source_id == "123"
    assert postings[0].title == "Marketing Manager"


def test_lever_parses_postings():
    payload = [
        {
            "id": "abc",
            "text": "Growth Marketer",
            "hostedUrl": "https://jobs.lever.co/acme/abc",
            "applyUrl": "https://jobs.lever.co/acme/abc/apply",
            "categories": {"location": "Bangalore"},
            "createdAt": 1750000000000,
            "descriptionPlain": "Run Google Ads",
        }
    ]
    with patch("httpx.get", return_value=FakeResponse(payload)):
        postings = lever.fetch("acme", "Acme")
    assert len(postings) == 1
    assert postings[0].source == "lever"
    assert postings[0].location == "Bangalore"


def test_ashby_parses_postings():
    payload = {
        "jobs": [
            {
                "id": "xyz",
                "title": "Brand Manager",
                "jobUrl": "https://jobs.ashbyhq.com/acme/xyz",
                "applyUrl": "https://jobs.ashbyhq.com/acme/xyz/apply",
                "location": "Pune",
                "isRemote": False,
                "publishedAt": "2026-06-15T00:00:00Z",
                "descriptionPlain": "Meta Ads and GA4",
            }
        ]
    }
    with patch("httpx.get", return_value=FakeResponse(payload)):
        postings = ashby.fetch("acme", "Acme")
    assert len(postings) == 1
    assert postings[0].source == "ashby"
    assert postings[0].location == "Pune"


def test_connector_failure_returns_empty_list_not_exception():
    import httpx

    with patch("httpx.get", side_effect=httpx.ConnectError("blocked")):
        assert greenhouse.fetch("acme", "Acme") == []
