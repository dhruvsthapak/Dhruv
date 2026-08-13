import datetime as dt

from app.services.cadence import compute_cadence


def days_ago(n):
    return dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=n)


class FakeEvent:
    def __init__(self, event_type, event_at):
        self.event_type = event_type
        self.event_at = event_at


def test_interview_needs_thank_you_next_day():
    events = [FakeEvent("interview_round", days_ago(3))]
    result = compute_cadence(status="interview", applied_at=days_ago(10), channel="cold_apply", events=events)
    assert result.next_action == "Send thank-you note"
    assert result.overdue is True


def test_thank_you_clears_interview_action():
    events = [
        FakeEvent("interview_round", days_ago(3)),
        FakeEvent("thank_you_sent", days_ago(2)),
    ]
    result = compute_cadence(status="interview", applied_at=days_ago(10), channel="cold_apply", events=events)
    assert result.next_action != "Send thank-you note"


def test_cold_apply_follow_up_after_5_days():
    result = compute_cadence(status="applied", applied_at=days_ago(6), channel="cold_apply", events=[])
    assert result.next_action == "Follow up on application"
    assert result.overdue is True


def test_cold_apply_not_overdue_before_5_days():
    result = compute_cadence(status="applied", applied_at=days_ago(2), channel="cold_apply", events=[])
    assert result.overdue is False


def test_referral_ask_follow_up_after_3_days():
    events = [FakeEvent("referral_ask_sent", days_ago(4))]
    result = compute_cadence(status="applied", applied_at=days_ago(4), channel="referral", events=events)
    assert result.next_action == "Follow up on referral ask"
    assert result.overdue is True


def test_silent_after_14_days_flags():
    events = [FakeEvent("ctc_discussion", days_ago(18))]
    result = compute_cadence(status="replied", applied_at=days_ago(30), channel="cold_apply", events=events)
    assert result.overdue is True
    assert "Silent" in result.next_action


def test_terminal_status_has_no_action():
    events = [FakeEvent("rejected", days_ago(1))]
    result = compute_cadence(status="rejected", applied_at=days_ago(20), channel="cold_apply", events=events)
    assert result.next_action is None
    assert result.overdue is False
