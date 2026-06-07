from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import User
from app.forms import UserForm

users_bp = Blueprint("users", __name__)


@users_bp.route("/")
def list_users():
    page = request.args.get("page", 1, type=int)
    pagination = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=12, error_out=False
    )
    return render_template(
        "users/list.html", users=pagination.items, pagination=pagination
    )


@users_bp.route("/<int:user_id>")
def profile(user_id):
    user = User.query.get_or_404(user_id)
    page = request.args.get("page", 1, type=int)
    pagination = user.posts.order_by(db.desc("created_at")).paginate(
        page=page, per_page=6, error_out=False
    )
    return render_template(
        "users/profile.html",
        user=user,
        posts=pagination.items,
        pagination=pagination,
    )


@users_bp.route("/register", methods=["GET", "POST"])
def register():
    form = UserForm()
    if form.validate_on_submit():
        if User.query.filter_by(username=form.username.data).first():
            flash("ეს მომხმარებლის სახელი უკვე დაკავებულია.", "danger")
        elif User.query.filter_by(email=form.email.data).first():
            flash("ეს ელფოსტა უკვე რეგისტრირებულია.", "danger")
        else:
            user = User(
                username=form.username.data,
                email=form.email.data,
                bio=form.bio.data or "",
                profile_image=form.profile_image.data or "",
            )
            db.session.add(user)
            db.session.commit()
            flash("მომხმარებელი წარმატებით შეიქმნა!", "success")
            return redirect(url_for("users.profile", user_id=user.id))
    return render_template("users/register.html", form=form)


@users_bp.route("/<int:user_id>/edit", methods=["GET", "POST"])
def edit(user_id):
    user = User.query.get_or_404(user_id)
    form = UserForm(obj=user)
    if form.validate_on_submit():
        existing_username = User.query.filter_by(username=form.username.data).first()
        if existing_username and existing_username.id != user.id:
            flash("ეს მომხმარებლის სახელი უკვე დაკავებულია.", "danger")
        else:
            existing_email = User.query.filter_by(email=form.email.data).first()
            if existing_email and existing_email.id != user.id:
                flash("ეს ელფოსტა უკვე რეგისტრირებულია.", "danger")
            else:
                user.username = form.username.data
                user.email = form.email.data
                user.bio = form.bio.data or ""
                user.profile_image = form.profile_image.data or ""
                db.session.commit()
                flash("პროფილი განახლდა.", "success")
                return redirect(url_for("users.profile", user_id=user.id))
    return render_template("users/edit.html", form=form, user=user)


@users_bp.route("/<int:user_id>/delete", methods=["POST"])
def delete(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash("მომხმარებელი წაიშალა.", "info")
    return redirect(url_for("users.list_users"))
