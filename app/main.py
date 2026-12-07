from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulCreate(BaseModel):
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


class MatkulUpdate(BaseModel):
    nama: str
    sks: int
    deskripsi: str | None = None


class MatkulResponse(BaseModel):
    id: int
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None

    model_config = {"from_attributes": True}


@app.get("/matkul", response_model=list[MatkulResponse])
def get_all_matkul(db: Session = Depends(get_db)):
    stmt = select(Matkul).order_by(Matkul.id)
    return db.scalars(stmt).all()


@app.post("/matkul", response_model=MatkulResponse, status_code=status.HTTP_201_CREATED)
def create_matkul(payload: MatkulCreate, db: Session = Depends(get_db)):
    existing = db.scalar(select(Matkul).where(Matkul.kode == payload.kode))
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Mata kuliah dengan kode '{payload.kode}' sudah terdaftar.",
        )

    matkul_baru = Matkul(
        kode=payload.kode,
        nama=payload.nama,
        sks=payload.sks,
        deskripsi=payload.deskripsi,
    )
    db.add(matkul_baru)
    db.commit()
    db.refresh(matkul_baru)
    return matkul_baru


# Pengayaan: PUT /matkul/{kode} dengan 404 bila kode tidak ditemukan
@app.put("/matkul/{kode}", response_model=MatkulResponse)
def update_matkul(kode: str, payload: MatkulUpdate, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not matkul:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan.",
        )

    matkul.nama = payload.nama
    matkul.sks = payload.sks
    matkul.deskripsi = payload.deskripsi
    db.commit()
    db.refresh(matkul)
    return matkul


# Pengayaan: DELETE /matkul/{kode} dengan 404 bila kode tidak ditemukan
@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def delete_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not matkul:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan.",
        )

    db.delete(matkul)
    db.commit()