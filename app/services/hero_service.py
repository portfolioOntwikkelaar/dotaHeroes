from app.api.dota_api import DotaAPI


class HeroService:
    def __init__(self):
        self.api = DotaAPI()

    def get_heroes(self):
        return self.api.get_hero_stats()

    def get_hero_detail(self, hero_id: int):
        return self.api.get_full_hero_detail(hero_id)
