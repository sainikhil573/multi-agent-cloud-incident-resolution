"""Deterministic incident simulation; never changes real infrastructure."""
import sqlite3, json, uuid
from contextlib import closing
from pathlib import Path

from .scenarios import load
from .providers.mock import supported

def evidence(scenario):
    return load(scenario)

def diagnose(scenario):
    data = evidence(scenario)
    result = supported(data["metrics"], data["logs"])
    action = "escalate" if result["confidence"] == "low" else ("simulate_restart_worker" if result["cause"] == "Memory exhaustion" else "observe_only")
    return {"scenario": scenario, **data, **result, "action": action}

class Store:
    def __init__(self, path: str | Path):
        self.path = str(path)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS incidents (id TEXT PRIMARY KEY, report TEXT, status TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY, incident TEXT, event TEXT, actor TEXT, ts TEXT DEFAULT CURRENT_TIMESTAMP)')
    def create(self, report):
        ident = str(uuid.uuid4())
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('INSERT INTO incidents VALUES (?,?,?)', (ident,json.dumps(report),'escalated' if report.get('escalated') or report.get('action') == 'escalate' else 'pending'))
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
