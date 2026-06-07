from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app.routes.main import main_bp
    from app.routes.users import users_bp
    from app.routes.posts import posts_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(users_bp, url_prefix="/users")
    app.register_blueprint(posts_bp, url_prefix="/posts")

    with app.app_context():
        db.create_all()
        _seed_demo_data()

    return app


def _seed_demo_data():
    from app.models import User, Post

    if User.query.first():
        return

    demo_users = [
        User(
            username="nino",
            email="nino@example.com",
            bio="ფოტოგრაფი თბილისიდან. მიყვარს ქუჩის ფოტოგრაფია.",
        ),
        User(
            username="giorgi",
            email="giorgi@example.com",
            bio="მოგზაური და ბუნების მოყვარული.",
        ),
        User(
            username="mariami",
            email="mariami@example.com",
            bio="საკვების ბლოგერი. ვამზადებ და ვაფასებ.",
        ),
    ]
    db.session.add_all(demo_users)
    db.session.commit()

    demo_posts = [
        Post(
            title="მზის ჩასვლა მთაწმინდაზე",
            description="დღევანდელი საღამო თბილისში წარმოუდგენელი ფერებით დასრულდა.",
            image_url="https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800",
            user_id=demo_users[0].id,
        ),
        Post(
            title="კახეთის ვენახები",
            description="რთველის სეზონი დაიწყო. შავი ფერი მთებზე.",
            image_url="https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?w=800",
            user_id=demo_users[1].id,
        ),
        Post(
            title="ხინკალი სახლში",
            description="საუკეთესო რეცეპტი — ცომი ნაზია, წვენი — სავსე.",
            image_url="https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=800",
            user_id=demo_users[2].id,
        ),
    ]
    db.session.add_all(demo_posts)
    db.session.commit()
