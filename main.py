from fastapi import FastAPI
import uvicorn

app=FastAPI()

users=[
    {'id':1,'full_name':'Azizbek Sobirov','bith_year':2000,'adress':'andijon',"phone_number":+998711234567 },
    {'id': 2, 'full_name': 'Azizilo Temirov', 'bith_year':2001, 'adress':'fargona','phone_number':+998970608232},
    {'id': 3, 'full_name': 'Bobur Aliyev', 'bith_year':2002,'adress':'namangan','phone_number':+998974561234},
    {'id': 4, 'full_name': 'Jamshid Abdurahimov', 'bith_year':2004, 'adress': 'toshkent','phone_number':+998974561934},
    {'id': 5, 'full_name': 'Abdurasil Fozilov', 'bith_year':2005, 'adress':'samarqand','phone_number':+998974561231},
    ]

@app.get("/users/")
def view_users()-> list[dict]:
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return user
    return {"message": "User not found"}

@app.get("/users/adress/{adress}")
def get_users_adress(adress: str):
    user = next((u for u in users if u["adress"] == adress), None)
    if user:
        return user
    return {"message": "User not found"}

if __name__=='__main__':
    uvicorn.run(app)
