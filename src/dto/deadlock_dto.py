from pydantic import BaseModel, RootModel

class GameStatistics(BaseModel):
    account_id: int
    match_id: int
    hero_id: int
    hero_level: int 
    player_kills: int 
    player_deaths: int 
    player_assists: int 
    denies: int 
    net_worth: int 
    last_hits: int

class Games(RootModel[list[GameStatistics]]):
    pass