from discord.ext import commands 
from discord import app_commands 
import discord 
from services.deadlock_service import DeadlockService
from dto.deadlock_dto import GameStatistics
from utils.discord_functions import create_embed

class Deadlock(commands.Cog):
    def __init__(self, bot):
        self.bot = bot 
        self.service = DeadlockService()

    def get_string(self, stat: GameStatistics):
        return f"""
        ID gry: {stat.match_id}
        ID gracza: {stat.account_id}
        ID postaci: {stat.hero_id}
        Kille: {stat.player_kills}
        Asysty: {stat.player_assists}
        Level: {stat.hero_level}
        Duszyczki: {stat.net_worth}
        Parry: {stat.denies}
        """

    @app_commands.command(name = "lastgame", description = "Get last game statistics")
    @app_commands.describe(query = "Steam ID 3")
    async def get_last_game_statistics(self, interaction: discord.Interaction, query: str):
        await interaction.response.defer()
        last_game_statistics: GameStatistics = await self.service.get_last_game_statistics(query)
        if last_game_statistics is not None:
            embed = create_embed("Deadlock statystyki", self.get_string(last_game_statistics), 123543)
            await interaction.followup.send(embed = embed)
        else:
            await interaction.followup.send("nie działa paruwo")                 

async def setup(bot: commands.Bot):
    await bot.add_cog(Deadlock(bot))