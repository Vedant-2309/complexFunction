import pytest
from datetime import date

from lib.access import date_of_birth, calculate_age, access_message

def test_date_of_birth():
    dob = date_of_birth("2010-01-10")
    assert dob.year == 2010
    assert dob.month == 1
    assert dob.day == 10

def test_calculate_age_is_16():
    today = date.today()
    dob = today.replace(year = today.year - 16)
    assert calculate_age(dob) == 16

def test_access_denied():
    today = date.today()
    dateString = today.replace(year = today.year - 15).strftime("%Y-%m-%d")

    message = access_message(dateString)

    assert "Access denied" in message
    assert "15" in message
    assert "16" in message

def test_access_granted():
    today = date.today()
    dateString = today.replace(year = today.year - 18).strftime("%Y-%m-%d")

    message = access_message(dateString)

    assert message == "Access granted."