from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import Base, engine, get_db
from app.models import DelayRecord

app = FastAPI(title='Pulse Escolar')
app.mount('/static', StaticFiles(directory='app/static'), name='static')
templates = Jinja2Templates(directory='app/templates')
Base.metadata.create_all(bind=engine)

@app.get('/')
def home(request: Request, db: Session = Depends(get_db)):
    total = db.query(func.count(DelayRecord.id)).scalar() or 0
    recent = db.query(DelayRecord).order_by(DelayRecord.created_at.desc()).limit(10).all()
    return templates.TemplateResponse('index.html', {'request': request, 'total': total, 'recent': recent})

@app.get('/tablet')
def tablet(request: Request):
    return templates.TemplateResponse('tablet.html', {'request': request})

@app.post('/tablet')
def submit(student_name: str = Form(...), class_name: str = Form(...), reason: str = Form(...), db: Session = Depends(get_db)):
    db.add(DelayRecord(student_name=student_name, class_name=class_name, reason=reason))
    db.commit()
    return RedirectResponse('/', status_code=303)

@app.get('/health')
def health():
    return {'status': 'ok'}
