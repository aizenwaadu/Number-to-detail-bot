import telebot
import requests
import json

# Telegram Bot Token
BOT_TOKEN = "BOT_TOKEN"

bot = telebot.TeleBot(BOT_TOKEN)

# API URL
API_URL = "https://num-to-info.alphamovies.workers.dev/api/numinfo?key=support-kro-sb&num="

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "📱 Send a mobile number to get info (JSON format).")

@bot.message_handler(func=lambda message: True)
def num_info(message):
    number = message.text.strip()

    try:
        # Searching message
        search_msg = bot.send_message(
            message.chat.id,
            f"🔍 Searching for: `{number}`",
            parse_mode="Markdown"
        )

        # API request
        response = requests.get(API_URL + number, timeout=10)
        data = response.json()

        # Convert to pretty JSON
        json_result = json.dumps(data, indent=4)

        result = f"📊 *Result:*\n```json\n{json_result}\n```"

        bot.edit_message_text(
            result,
            message.chat.id,
            search_msg.message_id,
            parse_mode="Markdown"
        )

    except requests.exceptions.RequestException:
        bot.send_message(message.chat.id, "❌ API connection error.")
    except ValueError:
        bot.send_message(message.chat.id, "❌ Invalid JSON response.")
    except Exception as e:
        bot.send_message(message.chat.id, f"⚠️ Error: {e}")

print("🤖 Bot Running...")
bot.infinity_polling()