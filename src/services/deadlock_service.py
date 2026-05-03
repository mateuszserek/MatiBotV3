from utils.deadlock_api_sender import DeadlockApi
import requests
from dto.deadlock_dto import * 
from utils.deadlock_api_sender import DeadlockApi

class DeadlockService:
    def __init__(self):
        self.base_players_url = "v1/players"
        self.match_history_url = "match-history"
        self.deadlock_api = DeadlockApi()

    async def get_last_game_statistics(self, steam_id: int):
        url = f"{self.base_players_url}/{steam_id}/{self.match_history_url}"
        try:
            response = await self.deadlock_api.get(url)
            parsed_game_statistic = Games.model_validate(response)
            return parsed_game_statistic.root[0]
        except requests.exceptions.HTTPError:
            print("error while loading data")
            return None
        except Exception as e:
            print(e)
            return None
