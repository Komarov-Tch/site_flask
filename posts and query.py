from app import app, db
from models import User, Post

if __name__ == '__main__':
    with app.app_context():
        name = 'Dima'
        dima = db.session.scalar(db.select(User).where(User.username == name))
        rita = db.session.scalar(db.select(User).where(User.username == 'Rita'))

        if dima is None:
            print(f'Пользователь {name} не найден')

        body = 'Я сегодня не пришла на занятие'
        post = db.session.scalar(rita.posts.select().where(Post.body == body))
        if post is None:
            post = Post(body=body, author=rita)
            db.session.add(post)
            db.session.commit()

        for author in (dima, rita):
            posts = db.session.scalar(author.posts.select().order_by(Post.id))
            print(author.username, posts)
