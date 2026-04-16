from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tech_final_v3.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    summary = db.Column(db.String(250))
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50))
    img_url = db.Column(db.String(500))
    date_posted = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    search = request.args.get('search')
    if search:
        posts = Post.query.filter(Post.title.contains(search) | Post.category.contains(search)).all()
    else:
        posts = Post.query.order_by(Post.date_posted.desc()).all()
    
    # Kategorileri dinamik çekiyoruz
    all_posts = Post.query.all()
    categories = sorted(list(set([p.category for p in all_posts])))
    
    stats = {'count': len(posts), 'categories': categories}
    return render_template('index.html', posts=posts, stats=stats)

@app.route('/ekle', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        new_post = Post(
            title=request.form['title'],
            summary=request.form['summary'],
            content=request.form['content'],
            category=request.form['category'],
            img_url=request.form['img_url']
        )
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_post.html')

if __name__ == '__main__':
    app.run(debug=True)