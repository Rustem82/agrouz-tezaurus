from app import app, db
from models import User
from werkzeug.security import generate_password_hash

# 🔽 ВАШ НОВЫЙ ПАРОЛЬ
<<<<<<< HEAD
NEW_PASSWORD = 'Polkistul1980'
=======
NEW_PASSWORD = 'NoviyParol123!'
>>>>>>> 388dcaebc858150ca35e036ec21fe9febeceeedd

with app.app_context():
    user = User.query.filter_by(username='admin').first()
    if user:
        user.password_hash = generate_password_hash(NEW_PASSWORD)
        db.session.commit()
        print(f"✅ Локальный пароль для admin успешно изменён на: {NEW_PASSWORD}")
    else:
        print("❌ Пользователь admin не найден в локальной базе!")