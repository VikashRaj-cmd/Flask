from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///project.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Project(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False) 
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"{self.sno} - {self.title}"   

@app.route("/", methods=['GET', 'POST'])
def hello_world():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['desc']
        project = Project(title=title, desc=desc)
        db.session.add(project)
        db.session.commit()
    
    allProject = Project.query.all()
    print(allProject)
    
    return render_template('index.html', allProject=allProject)
    
@app.route('/show')
def projects():
    allProject = Project.query.all()
    print(allProject)
    return 'this is projects page'
    
@app.route('/update/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['desc']
        project = Project.query.filter_by(sno=sno).first()
        project.title = title
        project.desc = desc
        db.session.add(project)
        db.session.commit()
        return redirect("/")
        
    project = Project.query.filter_by(sno=sno).first()
    return render_template('update.html', project=project) 
   
@app.route('/delete/<int:sno>')
def delete(sno):
    project = Project.query.filter_by(sno=sno).first()
    db.session.delete(project)
    db.session.commit()
    return redirect("/")

@app.route("/products")
def products():
    return "This is a product page"

if __name__ == "__main__":
    app.run(debug=True, port=600)
    