from bot import MatiBot 
import config

def main():
    bot = MatiBot()
    bot.run(config.DISCORD_TOKEN)

if __name__ == "__main__":
    main()