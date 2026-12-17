from flask import Flask
from flask import render_template, flash, redirect, url_for
from flask import request
from config import Config
from forms import Login, RegistrationForm
from extension import db
from models import User
from flask_migrate import Migrate
from flask_wtf import FlaskForm
from sqlalchemy.exc import IntegrityError
from flask_login import (LoginManager,
                         login_user,
                         logout_user,
                         current_user,
                         login_required)

app = Flask(__name__)  # создаем приложение Flask
app.config.from_object(Config)  # загружаем настройки из Config
db.init_app(app)  # подключаем базу данных
migrate = Migrate(app, db)  # включаем миграцию
login_manager = LoginManager(app)  # объект авторизации юзера
login_manager.login_view = 'login'  # указываем страницу входа
login_manager.login_message = 'Сначала зайдите на сайт'


@login_manager.user_loader
def load_user(user_id):
    try:
        user_id = int(user_id)
        return db.session.get(User, user_id)
    except (TypeError, ValueError):
        return None


@app.route('/registration', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:  # Если пользоваель уже вошел на сайт
        return redirect(url_for('index'))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data
        )

        user.set_password_hash(form.password.data)
        db.session.add(user)

        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash('Регистрация прервана. Ошибка')
        else:
            flash('Регистрация прошла успешно')

            return redirect(url_for('login'))
    return render_template('register.html',
                           title='Регистрация',
                           form=form)



#начнем отсюда
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = Login()
    if form.validate_on_submit():
        flash('Получен логин для пользователя {}, запомнить {}'.format(form.username.data, form.remember_me.data))
        return redirect(url_for('index'))
    return render_template('login.html', title='Вход', form=form)


@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Egor'}
    post = [{'autor': {'username': 'Тим Кук'},
             'body': 'Мы изобрели новый IPHONE 100 цена 10000$'
             },
            {'autor': {'username': 'Илон Маск'},
             'body': 'Наша тесла начала летать!'
             }]
    return render_template('index.html', title='Home', user=user, posts=post)


if __name__ == '__main__':
    app.run(debug=True)
