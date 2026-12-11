from datetime import timedelta

import pytest

from src.monapp.domain.errors import NoDailyRewardError, UserNotFoundError


def test_claim_grants_the_daily_reward(claim_daily_reward, collector, user_repository, clock):
    updated = claim_daily_reward.execute(collector.id)
    assert updated.balance == collector.balance + 100
    assert user_repository.find_by_id(collector.id).balance == collector.balance + 100
    assert updated.last_daily_claim == clock.now()


def test_claim_fails_twice_within_the_window(claim_daily_reward, collector):
    claim_daily_reward.execute(collector.id)
    with pytest.raises(NoDailyRewardError):
        claim_daily_reward.execute(collector.id)


def test_claim_succeeds_again_after_24_hours(claim_daily_reward, collector, clock):
    claim_daily_reward.execute(collector.id)
    clock.advance(timedelta(hours=24))
    updated = claim_daily_reward.execute(collector.id)
    assert updated.balance == collector.balance + 200


def test_claim_fails_when_user_is_unknown(claim_daily_reward):
    with pytest.raises(UserNotFoundError):
        claim_daily_reward.execute("fantome")
