from fastapi_offline import FastAPIOffline

app = FastAPIOffline()

my_list = ['niloo', 20, 'cat', 32, 9]

#CRUD======================================

@app.get('/welcome/')
def welcome():
    return {'Welcome': 'FastAPI'}


@app.get('/read_items/') #READ ITEMS
def read_items():
    return {'Items': my_list}


@app.get('/additem/{new_item}') 
def add_item(new_item:int):
    my_list.append(new_item)
    return f"New item: {new_item}, My list: {my_list}"


@app.get('/put/{old_item}/{new_item}')#UPDATE
def put_item(old_item:int, new_item:int):
    if old_item in my_list:
        index = my_list.index(old_item)
        my_list[index] = new_item
        return f"My list: {my_list}"
    else:
        return 'Not found!'

@app.get('/delete/{item}')#DELETE ITEM
def delete(item:int):
    if item in my_list:
        my_list.remove(item)
        return f"Item deleted! My list: {my_list}"
    else:
        return 'Item not found!'
