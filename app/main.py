from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.services.hero_service import HeroService

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

hero_service = HeroService()


@app.get("/")
def index(request: Request, search: str = None):
    heroes = hero_service.get_heroes()

    if search:
        heroes = [h for h in heroes if search.lower() in h["localized_name"].lower()]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "heroes": heroes
    })


@app.get("/hero/{hero_id}")
def hero_detail(request: Request, hero_id: int):
    hero = hero_service.get_hero_detail(hero_id)
    return templates.TemplateResponse("hero_detail.html", {
        "request": request,
        "hero": hero
    })
