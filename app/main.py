from fastapi import FastAPI,Request,Depends,Form,HTTPException
from fastapi.responses import HTMLResponse,RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import Base,engine,get_db
from .models import Application
Base.metadata.create_all(bind=engine)
app=FastAPI(title="CareerTrack")
app.mount("/static",StaticFiles(directory="app/static"),name="static")
templates=Jinja2Templates(directory="app/templates")
STATUSES=["Saved","Applied","Assessment","Interview","Offer","Rejected"]
@app.get("/",response_class=HTMLResponse)
def home(request:Request,db:Session=Depends(get_db)):
    items=db.scalars(select(Application).order_by(Application.created_at.desc())).all()
    counts={s:sum(a.status==s for a in items) for s in STATUSES}
    return templates.TemplateResponse("index.html",{"request":request,"items":items,"counts":counts,"statuses":STATUSES})
@app.post("/applications")
def add(company:str=Form(...),role:str=Form(...),location:str=Form("Remote"),job_type:str=Form("Internship"),status:str=Form("Applied"),applied_on:str=Form(""),link:str=Form(""),notes:str=Form(""),db:Session=Depends(get_db)):
    if not company.strip() or not role.strip(): raise HTTPException(400,"Company and role are required")
    if status not in STATUSES: raise HTTPException(400,"Invalid status")
    from datetime import date
    db.add(Application(company=company.strip(),role=role.strip(),location=location.strip(),job_type=job_type,status=status,applied_on=applied_on or date.today().isoformat(),link=link.strip(),notes=notes.strip()))
    db.commit()
    return RedirectResponse("/",status_code=303)
@app.post("/applications/{item_id}/status")
def change(item_id:int,status:str=Form(...),db:Session=Depends(get_db)):
    a=db.get(Application,item_id)
    if not a: raise HTTPException(404,"Application not found")
    if status not in STATUSES: raise HTTPException(400,"Invalid status")
    a.status=status;db.commit()
    return RedirectResponse("/",status_code=303)
@app.post("/applications/{item_id}/delete")
def delete(item_id:int,db:Session=Depends(get_db)):
    a=db.get(Application,item_id)
    if not a: raise HTTPException(404,"Application not found")
    db.delete(a);db.commit()
    return RedirectResponse("/",status_code=303)
@app.get("/health")
def health(): return {"status":"ok","application":"CareerTrack"}
