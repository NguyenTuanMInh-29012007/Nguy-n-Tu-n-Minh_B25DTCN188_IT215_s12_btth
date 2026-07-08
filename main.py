from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from model import Base
from schemas import CreateDocument
from database import get_db, engine
from document_service import get_list_documents, create_document_service, delete_document_service
app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/documents")
def get_all_documents(db: Session = Depends(get_db)):
    list_documents = get_list_documents(db)

    return {
        'status': 200,
        'message': 'Lấy danh sách thành công!',
        'data': list_documents
    }

@app.post("/documents", status_code=status.HTTP_201_CREATED)
def create_document( new_document:CreateDocument , db: Session = Depends(get_db)):
    document = create_document_service(new_document, db)

    return {
        'status': 201,
        'messgae': 'Thêm thành công!',
        'data': document
    }


@app.delete("/documents/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    document = delete_document_service(document_id, db)

    return {
        'status': 200,
        'message': 'Xóa thành công!',
        'data': document
    }
