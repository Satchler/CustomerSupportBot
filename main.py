from logic import DB_Manager2
from config import *
from telebot import TeleBot, types

bot = TeleBot('7659982410:AAG-wC9uqKS3KKWYyRRyRrX3Jof1arm4pTg')

manager = DB_Manager2(DATABASE)  

def gen_inline_markup():
    markup = types.InlineKeyboardMarkup(row_width=1)
    questions = manager.get_question()  
    buttons = []
    for question_id, question in questions:
        buttons.append(types.InlineKeyboardButton(text=question, callback_data=f'answer_{question_id}'))
    for i in range(0, len(buttons), 2):
        markup.row(*buttons[i:i+2])
    return markup

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я бот тех поддержки. Задавай вопросы:",
        reply_markup=gen_inline_markup()
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith('answer_'))
def answer_handler(call):
    question_id = int(call.data.split('_')[1])
    answer = manager.get_answer(question_id)

    if not answer:
        answer = "Извините, ответа на этот вопрос пока нет."

    # Отвечаем один раз
    bot.send_message(call.message.chat.id, answer)

    # Повторно показываем список вопросов
    markup = gen_inline_markup()
    bot.send_message(call.message.chat.id, "Выбери следующий вопрос:", reply_markup=markup)

    
    bot.answer_callback_query(call.id)

if __name__ == '__main__':
    bot.infinity_polling()



