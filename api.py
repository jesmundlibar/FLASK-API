from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Resource, Api, reqparse, fields, marshal_with, abort

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)
api = Api(app)

class UserModel(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(80), unique=True, nullable=False)

    def __repr__(self):
        return f"<User {self.username}, email: {self.email}>"
    
user_args = reqparse.RequestParser()
user_args.add_argument("username", type=str, help="Username is required", required=True)    
user_args.add_argument("email", type=str, help="Email is required", required=True)

user_fields = {
    'id': fields.Integer,
    'username': fields.String,
    'email': fields.String
}

class Users(Resource):
    @marshal_with(user_fields)
    def get(self):
        users = UserModel.query.all()
        return users
    
    #CREATE FUNCTION
    
    @marshal_with(user_fields)
    def post(self):
        args = user_args.parse_args()
        user = UserModel(username=args['username'], email=args['email'])
        db.session.add(user)
        db.session.commit()
        users = UserModel.query.all()
        return users, 201
    
    #READ FUNCTION

class User(Resource):
    @marshal_with(user_fields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, "Could not find user with that id")
        return user
    
    #UPDATE FUNCTION
    
    @marshal_with(user_fields)
    def patch(self, id):
        args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, "Could not find user with that id")
        user.name = args ['username']
        user.email = args ['email']
        db.session.commit()
        return user
    
    #DELETE FUNCTION
    
    @marshal_with(user_fields)
    def delete(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, "Could not find user with that id")
        db.session.delete(user)
        db.session.commit()
        users = UserModel.query.all() 
        return users 
       
    

api.add_resource(Users, '/api/users')    
api.add_resource(User, '/api/users/<int:id>')

@app.route('/')
def home():
    return '<h1>Welcome to the Home Page</h1>'

with app.app_context():
    db.create_all()
    print(" Database tables created!")

if __name__ == '__main__':
    app.run(debug=True)