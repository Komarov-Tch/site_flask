from app import app, db
from models import User

if __name__ == '__main__':
    with app.app_context():

        users = db.session.scalars(db.select(User).order_by(User.id)).all()

        if users:
            first_id = 1
            user = db.session.get(User, first_id)
            print(user.username)
