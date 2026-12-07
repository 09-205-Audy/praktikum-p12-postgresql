from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    matkul_baru = Matkul(
        kode="IF25-22030",
        nama="Kecerdasan Buatan",
        sks=3,
    )
    db.add(matkul_baru)
    db.commit()

    stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for mk in db.scalars(stmt).all():
        print(f"{mk.kode} - {mk.nama} ({mk.sks} SKS)")