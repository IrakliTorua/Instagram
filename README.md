# Flaskstagram — Instagram-ის გამარტივებული ვერსია

Flask + SQLite + SQLAlchemy ORM-ით აგებული გამარტივებული Instagram-ის მსგავსი ვებ-აპლიკაცია.

## ფუნქციონალი

### ძირითადი
- **მომხმარებლები (User)** — რეგისტრაცია, პროფილის ნახვა, რედაქტირება, წაშლა
- **პოსტები (Post)** — სათაური, აღწერა, სურათის URL, თარიღი
- **One-to-Many კავშირი** — ერთ მომხმარებელს მრავალი პოსტი
- **სრული CRUD** — შექმნა, ნახვა, რედაქტირება, წაშლა (პოსტებისთვისაც და მომხმარებლებისთვისაც)
- **Jinja2 templates** ლოგიკურად დაყოფილი (`users/`, `posts/`)
- **Bootstrap 5** დიზაინისთვის
- `get_or_404()` მომხმარებლისა და პოსტის მოძიებისთვის

### დამატებითი (Bonus)
- **კომენტარები** — დამატება/წაშლა
- **მოწონებები (Likes)** — toggle ფუნქციით, ერთი user × პოსტი = ერთი like
- **ძებნა** — პოსტების ძებნა სათაურისა და აღწერის მიხედვით
- **პროფილის სურათები** — Image URL-ის ფორმით
- **Pagination** — მთავარ გვერდზე, პროფილზე და მომხმარებლების სიაში
- **Demo seed data** — ბაზის პირველი შექმნისას ემატება 3 მომხმარებელი და 3 პოსტი

## პროექტის სტრუქტურა

```
instagram_flask/
├── app/
│   ├── __init__.py          # Flask app factory + DB init + seed
│   ├── models.py            # SQLAlchemy მოდელები (User, Post, Comment, Like)
│   ├── forms.py             # WTForms ფორმები
│   ├── routes/
│   │   ├── main.py          # / (feed, search)
│   │   ├── users.py         # /users/* (CRUD)
│   │   └── posts.py         # /posts/* (CRUD + likes/comments)
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── _pagination.html
│   │   ├── users/
│   │   └── posts/
│   └── static/css/style.css
├── config.py                # კონფიგურაცია
├── run.py                   # entry point
├── requirements.txt
├── instagram.db             # SQLite ბაზა (ავტომატურად იქმნება)
└── README.md
```

## გაშვების ინსტრუქცია

### 1. გადადით პროექტის საქაღალდეში
```bash
cd Desktop/instagram_flask
```

### 2. შექმენით ვირტუალური გარემო (რეკომენდებული)
```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. დააინსტალირეთ დამოკიდებულებები
```bash
pip install -r requirements.txt
```

### 4. გაუშვით აპლიკაცია
```bash
python run.py
```

### 5. გახსენით ბრაუზერში
```
http://127.0.0.1:5000
```

პირველი გაშვებისას ავტომატურად შეიქმნება `instagram.db` ფაილი და დაემატება demo მონაცემები (3 მომხმარებელი + 3 პოსტი).

## ძირითადი მარშრუტები

| Route | მეთოდი | აღწერა |
|-------|--------|--------|
| `/` | GET | მთავარი feed + ძებნა + pagination |
| `/users/` | GET | მომხმარებლების სია |
| `/users/<id>` | GET | მომხმარებლის პროფილი |
| `/users/register` | GET/POST | ახალი მომხმარებლის შექმნა |
| `/users/<id>/edit` | GET/POST | პროფილის რედაქტირება |
| `/users/<id>/delete` | POST | მომხმარებლის წაშლა |
| `/posts/create` | GET/POST | ახალი პოსტი |
| `/posts/<id>` | GET | პოსტის სრული ნახვა + კომენტარები |
| `/posts/<id>/edit` | GET/POST | პოსტის რედაქტირება |
| `/posts/<id>/delete` | POST | პოსტის წაშლა |
| `/posts/<id>/comment` | POST | კომენტარის დამატება |
| `/posts/comment/<id>/delete` | POST | კომენტარის წაშლა |
| `/posts/<id>/like/<user_id>` | POST | მოწონება/გაუქმება |

## მონაცემთა ბაზის სქემა

### User
- `id` (PK)
- `username` (unique)
- `email` (unique)
- `bio`
- `profile_image` (URL)
- `created_at`

### Post
- `id` (PK)
- `title`
- `description`
- `image_url`
- `created_at`
- `user_id` (FK → users.id)

### Comment
- `id` (PK)
- `content`
- `created_at`
- `user_id` (FK), `post_id` (FK)

### Like
- `id` (PK)
- `user_id` (FK), `post_id` (FK) — unique pair

### კავშირები
- `User` ──one-to-many──→ `Post` (`User.posts` / `Post.author`)
- `User` ──one-to-many──→ `Comment`
- `Post` ──one-to-many──→ `Comment` / `Like`
- წაშლისას: `cascade="all, delete-orphan"` — მომხმარებლის წაშლა ავტომატურად შლის მის პოსტებს, კომენტარებსა და მოწონებებს.

## დემო

1. გახსენი `http://127.0.0.1:5000` — დაინახავ პოსტებს.
2. დააჭირე **ახალი მომხმარებელი** → შეავსე ფორმა → დარეგისტრირდი.
3. დააჭირე **ახალი პოსტი** → აირჩიე ავტორი, ჩაწერე სათაური/აღწერა, ჩასვი სურათის URL.
4. გახსენი პოსტი → დატოვე კომენტარი, დააწექი ❤️.
5. ნავიგაცია: ზედა search bar-ში ჩაწერე საძიებო სიტყვა → მიიღებ გაფილტრულ feed-ს.

## ტექნოლოგიები

- **Flask 3.0** — web framework
- **Flask-SQLAlchemy 3.1** — ORM
- **Flask-WTF** — forms + CSRF protection
- **SQLite** — ჩაშენებული ბაზა
- **Bootstrap 5.3** + **Bootstrap Icons** — UI
