import sqlite3
from config import DATABASE
question = [ (_,) for _ in ([])]


answer =  [ (_,) for _ in ([])]
DB_NAME = 'shopqa.db'

class DB_Manager2:
    def __init__(self, database):
        self.database = database 


    def __executemany(self, sql, data):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.executemany(sql, data)
            conn.commit()

    def __select_data(self, sql, data = tuple()):
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute(sql, data)
            return cur.fetchall()

    def create_tables(self):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS shopqa(
                      question_id INTEGER PRIMARY KEY,
                      question TEXT,
                      answer TEXT)""") 
    
    def default_insert(self):
        questions = ['Как оформить заказ?',
                             
                              'Как узнать статус моего заказа?',

                                'Как отменить заказ?', 

                                'Что делать, если товар пришел поврежденным?',

                             'Как связаться с вашей технической поддержкой?',

                             'Как узнать информацию о доставке?',

                             'Связаться с оператором'
            
        ]
        answers = ['Для оформления заказа, пожалуйста, выберите интересующий вас товар и нажмите кнопку "Добавить в корзину", затем перейдите в корзину и следуйте инструкциям для завершения покупки.',
                            
                            'Вы можете узнать статус вашего заказа, войдя в свой аккаунт на нашем сайте и перейдя в раздел "Мои заказы". Там будет указан текущий статус вашего заказа.',

                            'Если вы хотите отменить заказ, пожалуйста, свяжитесь с нашей службой поддержки как можно скорее. Мы постараемся помочь вам с отменой заказа до его отправки.',

                            ' При получении поврежденного товара, пожалуйста, сразу свяжитесь с нашей службой поддержки и предоставьте фотографии повреждений. Мы поможем вам с обменом или возвратом товара.',

                            'Вы можете связаться с нашей технической поддержкой через телефон на нашем сайте или написать нам в чат-бота.',

                            'Информацию о доставке вы можете найти на странице оформления заказа на нашем сайте. Там указаны доступные способы доставки и сроки.'
                            
        ]
        data = list(zip(questions, answers))
        sql = 'INSERT INTO shopqa (question, answer) VALUES (?, ?)'
        self.__executemany(sql, data)

    def get_question(self):
        sql = 'SELECT question_id,question FROM shopqa'
        return self.__select_data(sql)
    
    def get_answer(self,question_id):
        sql = 'SELECT answer FROM shopqa WHERE question_id = ?'
        res = self.__select_data(sql, (question_id,))
        if res: return res[0][0]
        else: return None




if __name__ == '__main__':
    manager = DB_Manager2(DATABASE)
    manager.create_tables()
    manager.default_insert()
    


