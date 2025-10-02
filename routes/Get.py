from flask import Flask , Blueprint , jsonify , request
from database.data import Todo , JSON_Parser
from bson.objectid import ObjectId

get = Blueprint("Get" , __name__)


@get.route('/')
def Show_todos():
    try:
        User_todos = Todo.find({})
        data = JSON_Parser(User_todos)
        if data:
          return jsonify({"todos":data , "Success":True}) , 200
        else:
          return jsonify({"Error":"Error on Fetching Data from DB" , "Success":True})  ,400
    except:
       return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500

@get.route('/serach')
def Serach():
   try:
     query = request.args.get("q")

     user_todos = Todo.find({"task":{"$regex":query , "$options":"i"}})
     data = JSON_Parser(user_todos)

     if data:
        return jsonify({"todos":data , "Success":True}) , 200
     else:
        return jsonify({"Error":"Error on Fetching Data from DB"})  ,400
   except:
       return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500
      

@get.route('/<id>')
def One_todo(id):
   try:
       User_Todo = Todo.find_one({"_id":ObjectId(id)})
       if User_Todo:
          User_Todo['_id'] = str(User_Todo['_id'])
          return jsonify({"todos":User_Todo , "Success":True}) , 200
       else:
        return jsonify({"Error":"No Todo Found" , "Success":False})  ,400
   except:
       return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500
      

@get.route('/completed')
def Show_completed():
   try:
       User_Todo = Todo.find({"completed":True})
       if User_Todo:
          data = JSON_Parser(User_Todo)
          if data==[]:
            return jsonify({"Error":"No Todo Found" , "Success":False})  ,400    
          return jsonify({"todos":data , "Success":True}) , 200
   except:
       return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500
        