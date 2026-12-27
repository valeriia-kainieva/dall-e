# pip / pip3 install requests = библиотека, чтобы обращаться по URL-адресам
import requests

# API-ключ
KEY = 'OPENAI_API_KEY'

while True:
    def generate(message):
        url = 'https://api.openai.com/v1/images/generations'

        # объект, словарь
        headers = {
            'Authorization': f'Bearer {KEY}',
            'Content-Type': 'application/json'
            }
    
        response = requests.post(url, json={"prompt": message}, headers=headers)

        '''Проверяем статус ответа сервера. Если сервер вернет ответ как 200,
        то значит наш запрос обработался корректно и мы можем получить значение'''
    
        if response.status_code == 200:
            result = response.json()    # преобразовываю ответ в json, чтоб легко вывести на экран
            print(result)
        else:
            print("Error: ", response.text) # будет записан текст ошибки



    text = str(input('Что вы хотите нарисовать:'))
    generate(text) # на основе этого текста и нужно сгенерировать изображение

    
