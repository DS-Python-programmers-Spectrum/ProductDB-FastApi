from app.database import engines
from app.models import Base, User
from app.auth import hash_password
from sqlalchemy.orm import sessionmaker

for company, engine in engines.items():
    print(f"Resetting DB for {company}")

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    Session = sessionmaker(bind=engine)
    db = Session()

    user = User(
        username="anu",
        password=hash_password("anu123")
    )
    db.add(user)
    db.commit()
    db.close()

print("DATABASE RESET COMPLETE")
