from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import json, urllib.request

YANDEX_KEY = '86867cb2-fee4-4d6a-8090-a2f30324cde5'
URL = ('https://api.weather.yandex.ru/v2/forecast'
       '?lat=44.62&lon=33.53&lang=ru_RU')

CONDITIONS = {'clear': 'ясно', 'partly-cloudy': 'переменная облачность',
              'cloudy': 'облачно', 'overcast': 'пасмурно',
              'rain': 'дождь', 'snow': 'снег'}

JOKES = ['Программист ложится спать, ставит рядом два стакана: '
         'один с водой — если захочет пить, второй пустой — если не захочет.',
         'Почему программисты путают Хэллоуин и Рождество? '
         'Потому что 31 OCT равен 25 DEC.']

def weather():
    try:
        req = urllib.request.Request(URL, headers={'X-Yandex-Weather-Key': YANDEX_KEY})
        d = json.load(urllib.request.urlopen(req, timeout=15))['fact']
        return 'В Севастополе сейчас {} градусов, {}'.format(
            d['temp'], CONDITIONS.get(d['condition'], 'непонятно'))
    except Exception:
        return 'Не смог узнать погоду, нет связи'

def answer(text):
    low = text.lower().replace('ё', 'е')
    if 'погод' in low:
        return weather()
    if 'привет' in low:
        return 'Привет! Я Джарвис, твой ассистент.'
    if 'шутк' in low:
        return JOKES[0]
    if 'как дела' in low:
        return 'Отлично! Работаю без зарплаты.'
    return 'Команду не понял. Пока умею: погода, шутка, привет'

class JarvisApp(App):
    def build(self):
        box = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.out = Label(text='Джарвис запущен.\nНапиши команду:', font_size='20sp')
        box.add_widget(self.out)
        self.inp = TextInput(hint_text='Команда...', multiline=False, font_size='18sp',
                             size_hint=(1, 0.2))
        box.add_widget(self.inp)
        btn = Button(text='Сказать Джарвису', font_size='20sp', size_hint=(1, 0.2))
        btn.bind(on_press=self.send)
        box.add_widget(btn)
        return box

    def send(self, _):
        text = self.inp.text.strip()
        if not text:
            return
        self.inp.text = ''
        self.out.text = answer(text)

JarvisApp().run()
