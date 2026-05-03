from discord import Embed

def create_embed(new_title: str, new_description: str, new_color: int) -> Embed:  
    embed = Embed(
        color =  new_color,
        title = new_title,
        description = new_description
    )
    return embed