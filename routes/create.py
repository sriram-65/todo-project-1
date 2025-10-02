from flask import Flask , jsonify , request , Blueprint
import datetime
from database.data import Todo

Create = Blueprint("Create" , __name__)


@Create.route('/add' , methods=["POST"])
def Upload_task():
   try:
      task_name = request.json.get("task_name")
      if not task_name:
         return jsonify({"Error":"Pls Enter Task_name" , "Success":False}) , 400
      
      if len(task_name)<5:
         return jsonify({"Error":"Your task is too small" , "Success":False}) , 400
      
      data = {
         "task":task_name, 
         "completed":False,
         "Created_at":datetime.datetime.utcnow() , 
         "Updated_at":datetime.datetime.utcnow()
      }
      
      d = Todo.insert_one(data)
      data['_id'] = str(data['_id'])
      return jsonify({"msg":"Todo was added" , "Success":True , 'data':data}) , 200
   except Exception as e:
      return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500




      

