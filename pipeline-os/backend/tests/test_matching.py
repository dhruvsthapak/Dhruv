import dataclasses

from app.services.matching import score_job


@dataclasses.dataclass
class FakeJob:
    title: str
    jd_text: str
    company_name: str
    location: str | None = None
    remote_flag: bool = False
    salary_min: float | None = None
    salary_max: float | None = None


def test_hard_gate_rejects_director_title():
    job = FakeJob(title="Director of Marketing", jd_text="lead the team", company_name="Acme")
    score, breakdown, note = score_job(job)
    assert score == 0.0
    assert "gate_failed" in breakdown


def test_disqualifying_stack_as_core_competency_gates():
    job = FakeJob(
        title="Marketing Manager",
        jd_text="HubSpot is a core competency requirement for this role",
        company_name="Acme",
    )
    score, breakdown, _ = score_job(job)
    assert score == 0.0


def test_verified_skills_boost_score():
    job = FakeJob(
        title="Marketing Manager",
        jd_text="Run Meta Ads and Google Ads campaigns, report via GA4, GTM, Looker Studio",
        company_name="Acme D2C",
        location="Pune",
    )
    score, breakdown, _ = score_job(job)
    assert score > 0
    assert breakdown["sub_scores"]["skills_match"] > 0.3


def test_warm_path_boosts_score():
    job = FakeJob(title="Marketing Manager", jd_text="Meta Ads Google Ads GA4", company_name="Acme", location="Pune")
    cold_score, _, _ = score_job(job, warm_path=False)
    warm_score, _, _ = score_job(job, warm_path=True)
    assert warm_score > cold_score
