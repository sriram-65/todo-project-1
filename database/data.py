from pymongo import MongoClient

client = MongoClient("mongodb+srv://sriram65raja_db_user:1324sriram@cluster0.il1qjud.mongodb.net/")
db = client['TODOSDB']
Todo = db['Todos']


def JSON_Parser(cursor_instance):
    try:
        data = []
        for i in cursor_instance:
            i['_id'] = str(i['_id'])
            data.append(i)
        
        return data
    except:
        return False
