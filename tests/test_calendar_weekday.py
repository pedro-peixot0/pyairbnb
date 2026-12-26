"""Regression for endDayOfWeek integers observed in live October 2026 calendars."""
import pytest
from pyairbnb import CalendarConditions, CalendarContractError
from test_calendar_fixtures import conditions_fixture, month_fixture
from pyairbnb.parsers.calendar import parse_calendar


@pytest.mark.parametrize('weekday', [None, 0, 1, 2, 3, 4, 5, 6])
def test_preserves_nullable_sunday_zero_weekday(weekday):
    payload = conditions_fixture()
    payload['endDayOfWeek'] = weekday
    assert CalendarConditions.from_dict(payload).end_day_of_week == weekday


@pytest.mark.parametrize('weekday', [True, 1.5, 'MONDAY', -1, 7])
def test_rejects_non_weekday_values(weekday):
    payload = conditions_fixture()
    payload['endDayOfWeek'] = weekday
    with pytest.raises(CalendarContractError) as caught:
        CalendarConditions.from_dict(payload)
    assert caught.value.issues[0].path == '$.endDayOfWeek'


def test_month_with_live_numeric_condition_does_not_fall_back_to_raw():
    month = month_fixture()
    month['conditionRanges'][0]['conditions']['endDayOfWeek'] = 6
    parsed = parse_calendar([month])
    assert parsed[0].condition_ranges[0].conditions.end_day_of_week == 6
