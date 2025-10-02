from flask import Flask , Blueprint , request , jsonify
from bson.objectid import ObjectId
from database.data import Todo
import datetime

edit = Blueprint("Edit" , __name__)

@edit.route('/update/<id>' , methods=['POST'])
def Update_todo(id):
    try:
        User_todo = Todo.find_one({"_id":ObjectId(id)})

        if not User_todo:
           return jsonify({"Error":"No todo found" , "Success":False}) , 400
        
        New_task = request.json.get("newTask")

        Todo.find_one_and_update({"_id":ObjectId(id)} , {"$set":{
                "task":New_task,
                "Updated_at":datetime.datetime.utcnow()
        }})

        return jsonify({"msg":"Todo was Updated" , "Success":True}) , 200
    except:
      return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500
    

@edit.route('/set/<id>')
def Set_completed(id):
   try:
      User_todo = Todo.find_one({"_id":ObjectId(id)})

      if not User_todo:
           return jsonify({"Error":"No todo found" , "Success":False}) , 400
      val = not User_todo['completed']
      Todo.find_one_and_update({"_id":ObjectId(id)} , {"$set":{
         "completed":val
      }})

      return jsonify({"msg":"Completed Has Been Marked Successfully" , "Success":True}) , 200
   
   except:
        return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500

