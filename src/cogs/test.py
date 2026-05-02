from discord.ext import commands 
from discord import app_commands 
import discord 

class Test(commands.Cog):
    def __init__(self, bot):
        self.bot = bot 

    @app_commands.command(name = "test", description = "test command")
    @app_commands.describe(query = "test query")
    async def test(self, interaction: discord.Interaction, query: str):
        await interaction.response.send_message("test command działa")

async def setup(bot: commands.Bot):
    await bot.add_cog(Test(bot))