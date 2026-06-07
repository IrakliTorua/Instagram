from app import create_app, db
from app.models import User, Post, Comment, Like

app = create_app()


@app.shell_context_processor
def make_shell_context():
    return {"db": db, "User": User, "Post": Post, "Comment": Comment, "Like": Like}


if __name__ == "__main__":
    app.run(debug=True)
