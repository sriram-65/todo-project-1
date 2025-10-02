from flask import Flask , Blueprint , request , jsonify
from bson.objectid import ObjectId
from database.data import Todo


Delete = Blueprint("Delete" , __name__)

@Delete.route('/delete/<id>' , methods=["DELETE"])
def Delete_todo(id):
    try:
        User_todo = Todo.find_one({"_id":ObjectId(id)})

        if not User_todo:
           return jsonify({"Error":"No todo found" , "Success":False}) , 400
       
        Todo.find_one_and_delete({"_id":ObjectId(id)})
        return jsonify({"msg":"Todo has Been Successfully deleted" , "Success":True}) , 200
    
    except: 
        return jsonify({"Error":"Internal Server Error" , "Success":False}) , 500

# @Delete.route('/del-all')
# def Delete_all():
#     Todo.delete_many({})
#     return 'deleted...........'