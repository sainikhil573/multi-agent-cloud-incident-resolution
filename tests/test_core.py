import pytest
from incidentops.core import Store, diagnose

def test_approval(tmp_path):
    s=Store(tmp_path/'test.db'); i=s.create(diagnose('memory'))
    assert i['status']=='pending'
    assert s.decide(i['id'],True,'reviewer')['status']=='simulated'
    with pytest.raises(ValueError): s.decide(i['id'],True,'reviewer')

def test_rejection(tmp_path):
    s=Store(tmp_path/'test.db'); i=s.create(diagnose('dependency'))
    assert s.decide(i['id'],False,'reviewer')['status']=='rejected'

def test_policy(tmp_path):
    s=Store(tmp_path/'test.db'); i=s.create({'action':'arbitrary_shell'})
    with pytest.raises(ValueError): s.decide(i['id'],True,'reviewer')
    assert s.get(i['id'])['status']=='pending'

def test_evidence():
    assert diagnose('memory')['metrics']['memory_percent']==98
