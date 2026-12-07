from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    matkul_tanpa_commit = Matkul(
        kode="IF25-22035",
        nama="Pembelajaran Mesin",
        sks=3,
    )
    db.add(matkul_tanpa_commit)
    # db.commit() dihapus

# Buka sesi baru untuk mengecek apakah data benar-benar tersimpan di database
with Session(engine) as db_cek:
    stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for mk in db_cek.scalars(stmt).all():
        print(f"{mk.kode} - {mk.nama} ({mk.sks} SKS)")