from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import Post, User, Comment, Like
from app.forms import PostForm, CommentForm

posts_bp = Blueprint("posts", __name__)


def _user_choices():
    return [(u.id, u.username) for u in User.query.order_by(User.username).all()]


@posts_bp.route("/create", methods=["GET", "POST"])
def create():
    form = PostForm()
    form.user_id.choices = _user_choices()

    if not form.user_id.choices:
        flash("ჯერ შექმენით მომხმარებელი.", "warning")
        return redirect(url_for("users.register"))

    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            description=form.description.data,
            image_url=form.image_url.data,
            user_id=form.user_id.data,
        )
        db.session.add(post)
        db.session.commit()
        flash("პოსტი წარმატებით გამოქვეყნდა!", "success")
        return redirect(url_for("posts.view", post_id=post.id))
    return render_template("posts/create.html", form=form)


@posts_bp.route("/<int:post_id>")
def view(post_id):
    post = Post.query.get_or_404(post_id)
    comment_form = CommentForm()
    comment_form.user_id.choices = _user_choices()
    all_users = User.query.order_by(User.username).all()
    return render_template(
        "posts/view.html", post=post, comment_form=comment_form, all_users=all_users
    )


@posts_bp.route("/<int:post_id>/edit", methods=["GET", "POST"])
def edit(post_id):
    post = Post.query.get_or_404(post_id)
    form = PostForm(obj=post)
    form.user_id.choices = _user_choices()

    if form.validate_on_submit():
        post.title = form.title.data
        post.description = form.description.data
        post.image_url = form.image_url.data
        post.user_id = form.user_id.data
        db.session.commit()
        flash("პოსტი განახლდა.", "success")
        return redirect(url_for("posts.view", post_id=post.id))
    return render_template("posts/edit.html", form=form, post=post)


@posts_bp.route("/<int:post_id>/delete", methods=["POST"])
def delete(post_id):
    post = Post.query.get_or_404(post_id)
    user_id = post.user_id
    db.session.delete(post)
    db.session.commit()
    flash("პოსტი წაიშალა.", "info")
    return redirect(url_for("users.profile", user_id=user_id))


@posts_bp.route("/<int:post_id>/comment", methods=["POST"])
def add_comment(post_id):
    post = Post.query.get_or_404(post_id)
    form = CommentForm()
    form.user_id.choices = _user_choices()

    if form.validate_on_submit():
        comment = Comment(
            content=form.content.data,
            user_id=form.user_id.data,
            post_id=post.id,
        )
        db.session.add(comment)
        db.session.commit()
        flash("კომენტარი დაემატა.", "success")
    else:
        flash("კომენტარის დამატება ვერ მოხერხდა.", "danger")
    return redirect(url_for("posts.view", post_id=post.id))


@posts_bp.route("/comment/<int:comment_id>/delete", methods=["POST"])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    post_id = comment.post_id
    db.session.delete(comment)
    db.session.commit()
    flash("კომენტარი წაიშალა.", "info")
    return redirect(url_for("posts.view", post_id=post_id))


@posts_bp.route("/<int:post_id>/like/<int:user_id>", methods=["POST"])
def toggle_like(post_id, user_id):
    post = Post.query.get_or_404(post_id)
    user = User.query.get_or_404(user_id)

    existing = Like.query.filter_by(user_id=user.id, post_id=post.id).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
        flash("მოწონება გაუქმდა.", "info")
    else:
        like = Like(user_id=user.id, post_id=post.id)
        db.session.add(like)
        db.session.commit()
        flash("პოსტი მოეწონა!", "success")
    return redirect(url_for("posts.view", post_id=post.id))
