import requests
from functools import lru_cache
from typing import Dict, List, Any


class DotaAPI:
    """
    Wrapper rond OpenDota public API + dotaconstants GitHub data.
    Geen API key nodig.
    """

    BASE_URL = "https://api.opendota.com/api"
    ABILITIES_URL = "https://raw.githubusercontent.com/odota/dotaconstants/master/build/hero_abilities.json"

    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    # ==============================
    # HERO BASIS DATA
    # ==============================

    @lru_cache(maxsize=1)
    def get_hero_stats(self) -> List[Dict[str, Any]]:
        """
        Haalt alle hero stats op van OpenDota.
        Wordt gecached om API calls te beperken.
        """
        url = f"{self.BASE_URL}/heroStats"
        response = requests.get(url, timeout=self.timeout)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch hero stats: {response.status_code}")

        return response.json()

    def get_hero_by_id(self, hero_id: int) -> Dict[str, Any] | None:
        """
        Geeft specifieke hero terug op basis van ID.
        """
        heroes = self.get_hero_stats()
        return next((h for h in heroes if h["id"] == hero_id), None)

    # ==============================
    # WINRATE
    # ==============================

    def calculate_winrate(self, hero: Dict[str, Any]) -> float:
        """
        Berekent winrate op basis van pro wedstrijden.
        """
        pro_pick = hero.get("pro_pick", 0)
        pro_win = hero.get("pro_win", 0)

        if pro_pick == 0:
            return 0.0

        return round((pro_win / pro_pick) * 100, 2)

    # ==============================
    # ABILITIES
    # ==============================

    @lru_cache(maxsize=1)
    def get_all_abilities(self) -> Dict[str, Any]:
        """
        Haalt alle hero abilities mapping op.
        """
        response = requests.get(self.ABILITIES_URL, timeout=self.timeout)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch abilities: {response.status_code}")

        return response.json()

    def get_hero_abilities(self, hero_name: str) -> List[str]:
        """
        Geeft lijst van ability keys voor een hero.
        hero_name moet bv 'npc_dota_hero_axe' zijn.
        """
        abilities_data = self.get_all_abilities()

        if hero_name not in abilities_data:
            return []

        hero_data = abilities_data[hero_name]
        return hero_data.get("abilities", [])

    # ==============================
    # HERO DETAIL COMBINEREN
    # ==============================

    def get_full_hero_detail(self, hero_id: int) -> Dict[str, Any] | None:
        """
        Combineert:
        - basis stats
        - winrate
        - abilities
        """
        hero = self.get_hero_by_id(hero_id)

        if not hero:
            return None

        hero_name_key = hero.get("name")  # bv npc_dota_hero_axe
        abilities = self.get_hero_abilities(hero_name_key)
        winrate = self.calculate_winrate(hero)

        return {
    "id": hero["id"],

    # Voor weergave
    "localized_name": hero["localized_name"],

    # Voor afbeeldingen (axe.png)
    "image_name": hero["name"].replace("npc_dota_hero_", ""),

    "primary_attr": hero["primary_attr"],
    "attack_type": hero["attack_type"],
    "base_health": hero["base_health"],
    "base_mana": hero["base_mana"],
    "base_armor": hero["base_armor"],
    "move_speed": hero["move_speed"],
    "roles": hero.get("roles", []),
    "winrate": winrate,
    "abilities": abilities
}
