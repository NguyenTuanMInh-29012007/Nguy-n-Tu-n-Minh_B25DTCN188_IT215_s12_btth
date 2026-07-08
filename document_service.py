from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, status

from database import get_db
from model import LearnningModel
from schemas import CreateDocument



def get_list_documents(db: Session = Depends(get_db)):
    return db.query(LearnningModel).all()


def create_document_service(new_document: CreateDocument,db: Session = Depends(get_db)):
    document = LearnningModel(**new_document.model_dump())

    db.add(document)
    db.commit()
    db.refresh(document)

    return document


def delete_document_service( id: int,db: Session = Depends(get_db)):
    document = db.query(LearnningModel).filter(LearnningModel.id == id).first()

    delete_document = document
    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    db.delete(document)
    db.commit()

    return delete_document
