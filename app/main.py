from typing import Optional
from fastapi import FastAPI, Response, status,HTTPException
from pydantic import BaseModel
import random


app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    description: str | None = None
    tax: float | None = None

class User(BaseModel):
    username: str
    email: str
    full_name: str | None = None


class Post(BaseModel):
    title: str
    content: str
    published: bool = True       # default value = True
    rating: Optional[int] = None # optional field


my_posts = [{
  "title": "My First Post",
  "content": "This is an awesome post",
  "rating": 5,
  "id" : 2
}]


@app.get("/posts/")
def get_posts():
    return {"posts": my_posts}

@app.get("/posts/{id}")
def get_post(id: int, response : Response):
    for post in my_posts:
        if post["id"] == id:
            return {"post": post}
        if post["id"] != id:
            response.status_code = status.HTTP_404_NOT_FOUND
            return{"error": f"Post with : {id} not found"}

    return {"error": "Post not found"}



@app.post("/posts/", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    new_post = post.dict()
    new_post["id"] = random.randint(1, 10000)

    # ensure unique id
    while any(p["id"] == new_post["id"] for p in my_posts):
        new_post["id"] = random.randint(1, 10000)

    my_posts.append(new_post)
    return {"message": "Post created", "post": new_post}





@app.put("/posts/{id}")
def update_post(id: int, updated_post: Post):
    for index, post in enumerate(my_posts):
        if post["id"] == id:
            my_posts[index].update(updated_post.dict())
            return {"message": "Post updated", "post": my_posts[index]}
    return {"error": "Post not found"}



@app.delete("/posts/{id}")
def delete_post(id: int):
    for index, post in enumerate(my_posts):
        if post["id"] == id:
            deleted = my_posts.pop(index)
            return {"message": "Post deleted", "post": deleted}
    return {"error": "Post not found"}

