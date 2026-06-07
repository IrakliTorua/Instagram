from flask import Blueprint, render_template, request
from app.models import Post
from app.forms import SearchForm

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    page = request.args.get("page", 1, type=int)
    query = request.args.get("q", "", type=str).strip()

    posts_query = Post.query
    if query:
        like = f"%{query}%"
        posts_query = posts_query.filter(
            (Post.title.ilike(like)) | (Post.description.ilike(like))
        )

    pagination = posts_query.order_by(Post.created_at.desc()).paginate(
        page=page, per_page=6, error_out=False
    )

    search_form = SearchForm(q=query)
    return render_template(
        "index.html",
        posts=pagination.items,
        pagination=pagination,
        search_form=search_form,
        query=query,
    )
