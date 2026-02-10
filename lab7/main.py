import tkinter as tk
from tkinter import ttk, messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO
import threading
import json

#enter_city_name = input('Введите название города: ')

def get_weather(api_key, city_name, units="metric", lang="ru"):
    base_url = "http://api.openweathermap.org/data/2.5/weather" #основная ссылка
    params = {
        'q': city_name,  #название города
        'appid': api_key, #мой api ключ
        'units': units,  #единицы измерения
        'lang': lang #язык ответа
    }
    try:
        response = requests.get(base_url, params=params) #отправляем запрос
        response.raise_for_status()  
        
    
        weather_data = response.json() #преобразуем в нужный формат (массив: ключ-объект)
        
  
        if weather_data.get("cod") != 200:  #проверка на ошибку
            
            print(f"Ошибка: {weather_data.get('message', 'Неизвестная ошибка')}")
            return None
        
        return weather_data
    
        
    except requests.exceptions.RequestException as e:  # проверка на ошибки связынные с htpp-запросами
        print(f"Ошибка при запросе к API: {e}")
        return None
    except json.JSONDecodeError:    # проверка на ошибки связынные с обработкой json
        print("Ошибка при обработке JSON ответа")
        return None
    

def get_weather_info(data): # оформляем ответ

    try:
        weather_info = {
            "Город": f"{enter_city_name}",
            "Погода": f"{data['weather'][0]['description']}",
            "Температура" : f"{data['main']['temp']} °C]",
            "Влажность": f"{data['main']['humidity']} %",
            "Давление" : f"{data['main']['pressure']} hPa",
        }
        return weather_info
    
    except KeyError as e:
        print(f"Ошибка обработки данных погоды: отсутствующий ключ {e}")
        return None
        
#print(get_weather_info(get_weather('0b388f3012b1a956d40dffb6f9cb6346',enter_city_name)))

#word = input('Введите ваше слово: ')

def task_2_deictionary_get_info(word_for_search):

    
    api_key = '84a6d252-9b8b-4ad3-8a96-715c310ac064'

    base_url = f'https://www.dictionaryapi.com/api/v3/references/thesaurus/json/{word_for_search}?key={api_key}'

    try:
        '''response = requests.get(base_url) #отправляем запрос
        response.raise_for_status() 

        dictionary_data = response.json(response.text)'''
        data = requests.post(f'https://www.dictionaryapi.com/api/v3/references/thesaurus/json/{word_for_search}?key={api_key}')
        dictionary_data = json.loads(data.text)

        return dictionary_data
    
    except requests.exceptions.RequestException as e:  # проверка на ошибки связынные с htpp-запросами
        print(f"Ошибка при запросе к API: {e}")
        return None
    except json.JSONDecodeError:    # проверка на ошибки связынные с обработкой json
        print("Ошибка при обработке JSON ответа")
        return None
    
def get_dictionary_info(data): # оформляем ответ

    first_item = data[0] #в data возвращают список, здесь переделываем его в словарь
    try:
        dictionary_info = {
            "Слово": f"{word}",
            "Синонимы ": f"{first_item['meta']['syns']}",
            "Антонимы": f"{first_item['meta']['ants']}",
            "Другие формы слова" : f"{first_item['meta']['stems']}"
        }

        return dictionary_info
    
    except KeyError as e:
        print(f"Ошибка обработки данных: отсутствующий ключ {e}")
        return None
    

#print(get_dictionary_info(task_2_deictionary_get_info(word)))

current_image_ref = None #хранение текущего изображения

def load_image_thread(image_label, next_button, root):

    try:
        response = requests.get("https://nekos.best/api/v2/neko", timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        image_url = data["results"][0]["url"]
        
        if image_url.endswith('.gif'): # проверка на гифку
            root.after(100, lambda: load_image(image_label, next_button, root))
            return
        
        img_response = requests.get(image_url, timeout=10)
        img_response.raise_for_status()
        
        img_data = BytesIO(img_response.content)
        img = Image.open(img_data)
        
        max_size = (400, 400)
        img.thumbnail(max_size, Image.Resampling.LANCZOS)
        
        photo = ImageTk.PhotoImage(img)
        
        root.after(0, lambda: display_image(photo, image_label, next_button))
        
    except Exception: #если ошибка, то пробуем снова через 100 мс
        
        root.after(100, lambda: load_image(image_label, next_button, root))

def display_image(photo, image_label, next_button): #отображает изображение

    global current_image_ref
    current_image_ref = photo
    image_label.config(image=photo)
    next_button.config(state=tk.NORMAL)

def load_image(image_label, next_button, root):

    next_button.config(state=tk.DISABLED)
    thread = threading.Thread(
        target=load_image_thread,
        args=(image_label, next_button, root)
    )
    thread.daemon = True
    thread.start()

def create_gui():
    root = tk.Tk()
    root.title("Neko картинки")
    root.geometry("450x500")
    
    image_frame = tk.Frame(root, relief=tk.SUNKEN, borderwidth=1, bg="white")
    image_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
    
    image_label = tk.Label(image_frame, bg="white")
    image_label.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
    
    next_button = tk.Button(
        root,
        text="Следующая картинка",
        width=20,
        height=2
    )
    next_button.pack(pady=10)
    
    next_button.config(
        command=lambda: load_image(image_label, next_button, root)
    )
    
    load_image(image_label, next_button, root)
    return root

def main():
    root = create_gui()
    root.mainloop()

if __name__ == "__main__":
    main()