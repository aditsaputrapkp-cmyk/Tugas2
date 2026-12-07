from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    q = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for m in db.scalars(q):
        print(m.kode, m.nama)

    baru = Matkul(kode="IF25-22016", nama="Inteligensi Buatan", sks=3)
    db.add(baru)
    # db.commit() sengaja dihapus untuk Soal 4.
    db.refresh(baru)
    print("id baru:", baru.id)
