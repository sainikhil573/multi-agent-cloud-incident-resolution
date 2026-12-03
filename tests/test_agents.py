import pytest
from incidentops.core import evidence
from incidentops.providers.mock import MockProvider

@pytest.mark.parametrize("scenario,cause", [("memory","Memory exhaustion"),("cpu","CPU saturation"),("disk","Disk space exhaustion"),("dependency","Upstream dependency failure"),("database","Database connection failure"),("unknown","Unknown")])
def test_diagnosis(scenario,cause):
    assert MockProvider().diagnose(**evidence(scenario))["cause"] == cause
