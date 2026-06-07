from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, URL, Optional


class UserForm(FlaskForm):
    username = StringField(
        "მომხმარებლის სახელი",
        validators=[DataRequired(), Length(min=2, max=64)],
    )
    email = StringField(
        "ელფოსტა", validators=[DataRequired(), Email(), Length(max=120)]
    )
    bio = TextAreaField("ბიო", validators=[Optional(), Length(max=500)])
    profile_image = StringField(
        "პროფილის სურათის ბმული",
        validators=[Optional(), URL(message="შეიყვანეთ მართებული URL"), Length(max=500)],
    )
    submit = SubmitField("შენახვა")


class PostForm(FlaskForm):
    title = StringField(
        "სათაური", validators=[DataRequired(), Length(min=2, max=200)]
    )
    description = TextAreaField("აღწერა", validators=[DataRequired()])
    image_url = StringField(
        "სურათის ბმული",
        validators=[
            DataRequired(),
            URL(message="შეიყვანეთ მართებული URL"),
            Length(max=500),
        ],
    )
    user_id = SelectField("ავტორი", coerce=int, validators=[DataRequired()])
    submit = SubmitField("გამოქვეყნება")


class CommentForm(FlaskForm):
    user_id = SelectField("მომხმარებელი", coerce=int, validators=[DataRequired()])
    content = TextAreaField(
        "კომენტარი", validators=[DataRequired(), Length(min=1, max=1000)]
    )
    submit = SubmitField("გაგზავნა")


class SearchForm(FlaskForm):
    q = StringField("ძებნა", validators=[Optional(), Length(max=200)])
    submit = SubmitField("ძებნა")
