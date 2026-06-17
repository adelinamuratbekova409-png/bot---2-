import telebot

TOKEN = "8627436022:AAF9aP7wryUNNiG-SwLreLRDJ7Jm5DWMgzw"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я бот.Используй команды: /video, /photo, /audio, /file")

@bot.message_handler(commands=['video'])
def video(message):
    video_url = "https://www.youtube.com/watch?v=tiHFoY12pmk&list=RDMM&start_radio=1&rv=QQgH4IRbMSs"
    bot.send_message(message.chat.id,f"Вот видео: {video_url}")

@bot.message_handler(commands=['photo'])
def send_photo(message):
    photo_url ="https://yandex.ru/images/search?from=tabbar&img_url=https%3A%2F%2Fi.pinimg.com%2F736x%2F41%2F1e%2F85%2F411e850fe41823601defe481e7393455.jpg&lr=10309&pos=2&rpt=simage&text=%D1%84%D0%BE%D1%82%D0%BE%20%D0%BB%D1%83%D0%BD%D1%8B"
    bot.send_photo(message.chat.id, photo_url)

@bot.message_handler(commands=['audio'])
def send_audio(message):
    audio_url = "https://sample-videos.com/audio/mp3/crowd-cheering.mp3"
    bot.send_audio(message.chat.id, audio_url)

@bot.message_handler(commands=['file'])
def send_file(message):
    document_url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    bot.send_document(message.chat.id, document_url)

bot.infinity_polling()


