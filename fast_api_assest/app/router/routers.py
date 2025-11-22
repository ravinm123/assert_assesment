from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from pydantic import BaseModel
from ..db.database import get_db
from ..utils.utils import generate_pdf_report
from datetime import date
from ..models.models import AssertModel,AssertUpdateModel

router = APIRouter(prefix="/assets", tags=["Assets"])

@router.post("/")
def add_asset(asset: AssertModel, db=Depends(get_db)):
    cursor, conn = db
    query = """INSERT INTO assets (name, category, purchase_date, serial_number)
            VALUES (%s, %s, %s, %s)"""
    cursor.execute(query, (asset.name, asset.category, asset.purchase_date, asset.serial_number))
    conn.commit()
    return {"message": "Asset added successfully", "id": cursor.lastrowid}


@router.get("/")
def list_assets(db=Depends(get_db)):
    cursor, _ = db
    cursor.execute("SELECT * FROM assets")
    return cursor.fetchall()


@router.put("/{id}")
def update_asset(id: int, asset: AssertUpdateModel, db=Depends(get_db)):
    cursor, conn = db

    fields = []
    values = []

    for key, value in asset.dict(exclude_unset=True).items():
        fields.append(f"{key}=%s")
        values.append(value)

    if not fields:
        raise HTTPException(400, "Nothing to update")

    values.append(id)
    query = f"UPDATE assets SET {', '.join(fields)} WHERE id=%s"
    
    cursor.execute(query, tuple(values))
    conn.commit()

    return {"message": "Asset updated successfully"}

@router.delete("/{id}")
def delete_asset(id: int, db=Depends(get_db)):
    cursor, conn = db
    cursor.execute("DELETE FROM assets WHERE id=%s", (id,))
    conn.commit()

    return {"message": "Asset deleted successfully"}

@router.get("/report/pdf")
def generate_report(background: BackgroundTasks, db=Depends(get_db)):
    cursor, _ = db
    cursor.execute("SELECT id, name, category, purchase_date FROM assets")
    assets = cursor.fetchall()

    file_path = "generated_reports/assets_report.pdf"

    background.add_task(generate_pdf_report, assets, file_path)

    return {"message": "PDF generation started", "file": file_path}


