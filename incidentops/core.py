"""Deterministic incident simulation; never changes real infrastructure."""
import sqlite3, json, uuid
from contextlib import closing
from pathlib import Path

SCENARIOS = {
    'memory': {'metrics': {'memory_percent': 98}, 'logs': ['OOMKilled: worker exceeded memory limit'], 'cause': 'Memory exhaustion', 'action': 'simulate_restart_worker'},
    'dependency': {'metrics': {'http_503_percent': 45}, 'logs': ['Upstream dependency unavailable'], 'cause': 'Upstream dependency failure', 'action': 'observe_only'},
}

def evidence(scenario):
    item = SCENARIOS[scenario]
    return {'metrics': item['metrics'].copy(), 'logs': item['logs'][:]}

def diagnose(scenario):
    item = SCENARIOS[scenario]
    return {'scenario': scenario, **evidence(scenario), 'cause': item['cause'], 'action': item['action']}

class Store:
    def __init__(self, path: str | Path):
        self.path = str(path)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS incidents (id TEXT PRIMARY KEY, report TEXT, status TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY, incident TEXT, event TEXT, actor TEXT, ts TEXT DEFAULT CURRENT_TIMESTAMP)')
    def create(self, report):
        ident = str(uuid.uuid4())
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('INSERT INTO incidents VALUES (?,?,?)', (ident,json.dumps(report),'pending'))
            db.execute('INSERT INTO audit(incident,event,actor) VALUES (?,?,?)',(ident,'created','system'))
        return self.get(ident)
    def get(self, ident):
        with closing(sqlite3.connect(self.path)) as db:
            row=db.execute('SELECT report,status FROM incidents WHERE id=?',(ident,)).fetchone()
            if not row: raise KeyError(ident)
            audit=db.execute('SELECT event,actor,ts FROM audit WHERE incident=? ORDER BY id',(ident,)).fetchall()
        return {'id':ident,'report':json.loads(row[0]),'status':row[1],'audit':audit}
    def decide(self, ident, approve, actor):
        if not actor.strip(): raise ValueError('Actor required')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('BEGIN IMMEDIATE')
            row=db.execute('SELECT report,status FROM incidents WHERE id=?',(ident,)).fetchone()
            if not row: raise KeyError(ident)
            if row[1]!='pending': raise ValueError('Already decided')
            action=json.loads(row[0])['action']
            if approve and action not in {'simulate_restart_worker','observe_only'}: raise ValueError('Action not allowed')
            status=('simulated' if action=='simulate_restart_worker' else 'observed') if approve else 'rejected'
            db.execute('UPDATE incidents SET status=? WHERE id=?',(status,ident))
            db.execute('INSERT INTO audit(incident,event,actor) VALUES (?,?,?)',(ident,status,actor))
        return self.get(ident)
