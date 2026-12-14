from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import (DataRequired, Email, EqualTo, Length, ValidationError)

from extension import db
from models import User


class Login(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')


class RegistrationForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired(), Length(max=64)])
    email = StringField('Электронная почта', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Пароль', validators=[DataRequired(), Length(min=8, max=128)])
    password2 = PasswordField('Повторите пароль',
                              validators=[DataRequired(), EqualTo('password', message='Пароли не совпадают')])
    submit = SubmitField('Зарегистрироваться')

    def validate_username(self, field):
        field.data = field.data.strip()
        query = db.select(User).where(User.username == field.data)
        user = db.session.scalars(query)
        if user is not None:
            raise ValidationError('Это имя уже занято')

    def validate_email(self, field):
        field.data = field.data.strip()
        query = db.select(User).where(User.email == field.data)
        user = db.session.scalars(query)
        if user is not None:
            raise ValidationError('Эта почта уже зарегистрирована')
