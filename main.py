import telebot
import openai

bot = telebot.TeleBot("8648449812:AAFxzFEsLBEFtYoZhVZPr5ZFxNDsAraQVWY")
client = openai.OpenAI(api_key = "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")

@bot.message_handler(content_types = ["text"])
def send_message(message):
    user_text = message.text

    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [{"role":"user", "content":user_text}],
        max_tokens = 300,
        temperature = 0.8
    )
    bot.send_message(message.chat.id, str(response.choices[0],message.content))

bot.infinity_polling()