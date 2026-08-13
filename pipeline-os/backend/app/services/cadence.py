"""Follow-up cadence engine (KICKOFF_PROMPT.txt):

  interview round logged  -> thank-you due   +1 day
  referral ask sent       -> follow-up due   +3 days
  cold apply (no reply)   -> follow-up due   +5 days
  follow-up already sent  -> next follow-up  +7 days
  no activity for >14 days on an open thread -> silent flag

This runs on read (no scheduler needed for Phase 1): given an application and
its event log, derive the single next action and whether it's overdue "now".
"""
from __future__ import annotations

import dataclasses
import datetime as dt

TERMINAL_STATUSES = {"rejected", "offer"}

# Event types that count as "the other side responded" and clear a pending ask.
# (interview_round is handled separately above, since it starts its own thank-you clock.)
RESPONSE_EVENTS = {"response", "viewed", "rejected", "offer", "ctc_discussion"}


@dataclasses.dataclass
class CadenceResult:
    next_action: str | None
    next_action_due: dt.datetime | None
    overdue: bool
    days_since_last_event: int | None


def _ensure_aware(value: dt.datetime) -> dt.datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=dt.timezone.utc)
    return value


def compute_cadence(
    *,
    status: str,
    applied_at: dt.datetime,
    channel: str,
    events: list,
    now: dt.datetime | None = None,
) -> CadenceResult:
    now = _ensure_aware(now or dt.datetime.now(dt.timezone.utc))

    if status in TERMINAL_STATUSES:
        return CadenceResult(None, None, False, None)

    ordered = sorted(events, key=lambda e: _ensure_aware(e.event_at))
    last_event = ordered[-1] if ordered else None
    last_at = _ensure_aware(last_event.event_at) if last_event else _ensure_aware(applied_at)
    days_since_last_event = (now - last_at).days

    next_action: str | None = None
    due: dt.datetime | None = None

    # Only the most recent event drives the cadence rule — an interview round
    # buried earlier in the thread that's since been superseded by a later
    # event (thank-you sent, a CTC discussion, a rejection, ...) no longer
    # owes a thank-you note.
    if last_event is not None and last_event.event_type == "interview_round":
        next_action = "Send thank-you note"
        due = last_at + dt.timedelta(days=1)
    elif last_event is None:
        # nothing logged beyond the application itself
        if channel == "referral":
            next_action = "Follow up on referral ask"
            due = _ensure_aware(applied_at) + dt.timedelta(days=3)
        else:
            next_action = "Follow up on application"
            due = _ensure_aware(applied_at) + dt.timedelta(days=5)
    elif last_event.event_type == "referral_ask_sent":
        next_action = "Follow up on referral ask"
        due = last_at + dt.timedelta(days=3)
    elif last_event.event_type == "applied":
        next_action = "Follow up on cold application"
        due = last_at + dt.timedelta(days=5)
    elif last_event.event_type == "followup_sent":
        next_action = "Send next follow-up"
        due = last_at + dt.timedelta(days=7)
    elif last_event.event_type in RESPONSE_EVENTS:
        # they responded; nothing due unless it's gone quiet again (handled below)
        next_action = None
        due = None
    else:
        next_action = "Follow up"
        due = last_at + dt.timedelta(days=7)

    overdue = bool(due and now > due)

    # Silent flag: no activity for >14 days on a thread that isn't otherwise
    # already flagged overdue with a shorter-fuse action.
    if days_since_last_event is not None and days_since_last_event > 14:
        overdue = True
        if next_action is None:
            next_action = "Silent >14 days — send a check-in"
            due = last_at + dt.timedelta(days=14)

    return CadenceResult(next_action, due, overdue, days_since_last_event)
