import discord 
from discord.ext import commands

class MatiBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default() 
        intents.message_content = True 
        super().__init__(command_prefix="/", intents = intents)

    async def setup_hook(self):
        extensions = [
            "cogs.test",
            "cogs.deadlock"
        ]
        for ext in extensions:
            await self.load_extension(ext)
        await self.tree.sync()

    async def on_ready(self):
        print(f"Logged in as {self.user}")