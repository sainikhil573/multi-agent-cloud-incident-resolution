import os
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .core import Store
from .graph import build_graph
app=FastAPI(title='IncidentOps simulation')
class Incident(BaseModel):
    scenario: Literal['memory','dependency']
class Decision(BaseModel):
    approve: bool
    actor: str

def store(): return Store(os.getenv('INCIDENT_DB','incidents.db'))
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/incidents',status_code=201)
def create(body: Incident):
    report=build_graph(os.getenv('BEDROCK_MODEL_ID')).invoke({'scenario':body.scenario})
    return store().create(report)
@app.get('/incidents/{ident}')
def get(ident: str):
    try: return store().get(ident)
    except KeyError: raise HTTPException(404,'Not found')
@app.post('/incidents/{ident}/decision')
def decide(ident: str, body: Decision):
    try: return store().decide(ident,body.approve,body.actor)
    except KeyError: raise HTTPException(404,'Not found')
    except ValueError as e: raise HTTPException(409,str(e))
