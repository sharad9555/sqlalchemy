from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import sessionmaker,declarative_base,session
from fastapi import FastAPI,Depends
DATABASE_URL="sqlite:///./tests.db"
app=FastAPI()
engine=create_engine(
    
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
sessionLocal=sessionmaker(bind=engine)
Base=declarative_base()
class Todo(Base):
    __tablename__="todos"
    id=Column(Integer,primary_key=True,index=True)
    tittle=Column(String)
    completed=Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db=sessionLocal()
    try:
        yield db

    finally:
        db.close()   

@app.post("/todos")
def create_todo(tittle:str,db:session=Depends(get_db)):
    todo=Todo(tittle=tittle,completed='False')
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "messege":"Todo created",
        "data":todo
    }

