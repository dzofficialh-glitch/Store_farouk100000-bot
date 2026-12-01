import os
import threading
from flask import Flask

# نستوردو البوت
from bot import bot

app = Flask(__name__)

@app.route('/')
@app.route('/health')
def health():
    return "Bot is running", 200

def run_bot():
    # نشغلو البوت في الخلفية
    bot.infinity_polling()

if __name__ == "__main__":
    # نشغلو البوت في Thread منفصل
    threading.Thread(target=run_bot, daemon=True).start()
    
    # نشغلو الويب سيرفر تاع Render
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
