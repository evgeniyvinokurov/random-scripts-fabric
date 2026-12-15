import random
import json


from fastapi import FastAPI
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from uuid import uuid4

from classes.char import Char
from classes.post import Post
from classes.sentence import Sentence
from classes.user import User

from classes.mqsender import mqsender



app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")



@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    prefeed = Post.all()
    precounted = Char.all()
    user = User.get()
    
    if len(prefeed) == 0:
        data = Sentence.getData()["data"]
        i = 0
        while i < 2:
            prefeed.append(Post(Sentence(data), None))
            i = i + 1

    return templates.TemplateResponse(
        request=request, name="index.html", context={"prefeed": prefeed, "precounted": precounted, "user": user}
    )


@app.post("/post/get/", response_class=JSONResponse)
def read_item(request: Request):
    try:
        data = Sentence.getData()["data"]
        post = Post(Sentence(data), None)

        check = False

        if random.randint(50,150) % 7 == 0:
           check = Post.check()

        return JSONResponse({"status": "ok", "post": {"id": post.id, "text": post.text, "time": post.time}, "check": check})      
    except:
        return JSONResponse({"status": "error", "code": "WRONG DATA"})


@app.post("/post/set/", response_class=JSONResponse)
async def update_item(request: Request):
    post = await request.json()    
    try:
        p = Post(None, post["id"])
        p.time = post["time"]
        p.save() 
        
        posts = Post.all()
        posts.sort(key=lambda x: x["time"], reverse=True)        

        mqsender.send(json.dumps(posts[0]))

        return JSONResponse({"status": "ok"})
    except:
        return JSONResponse({"status": "error", "code": "WRONG DATA"})


@app.post("/char/remove/", response_class=JSONResponse)
async def remove_char(request: Request):
    char = await request.json()    
    try:
        c = Char(None, char["id"])
        c.remove() 

        return JSONResponse({"status": "ok"})
    except:
        return JSONResponse({"status": "error", "code": "WRONG DATA"})

