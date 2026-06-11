from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock

import threading
import math
import random


def pollard_rho(n):
    if n % 2 == 0:
        return 2

    x = random.randint(2, n - 1)
    y = x
    c = random.randint(1, n - 1)
    d = 1

    def f(v):
        return (v * v + c) % n

    while d == 1:
        x = f(x)
        y = f(f(y))
        d = math.gcd(abs(x - y), n)

    return d


def factorize(n, res=None):
    if res is None:
        res = {}

    if n == 1:
        return res

    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        res[n] = res.get(n, 0) + 1
        return res

    d = pollard_rho(n)
    factorize(d, res)
    factorize(n // d, res)

    return res


def format_result(n, factors):
    parts = []
    for k in sorted(factors):
        e = factors[k]
        if e == 1:
            parts.append(str(k))
        else:
            parts.append(f"{k}^{e}")
    return f"{n} = " + " x ".join(parts)


class UI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        self.input = TextInput(hint_text="Enter number", multiline=False)
        self.button = Button(text="Factorize")
        self.output = Label(text="")

        self.button.bind(on_press=self.start)

        self.add_widget(self.input)
        self.add_widget(self.button)
        self.add_widget(self.output)

    def start(self, _):
        self.button.disabled = True
        self.output.text = "Processing..."

        t = threading.Thread(target=self.worker)
        t.start()

    def worker(self):
        try:
            n = int(self.input.text)
            factors = factorize(n)
            result = format_result(n, factors)
        except:
            result = "Invalid input"

        Clock.schedule_once(lambda dt: self.update(result), 0)

    def update(self, text):
        self.output.text = text
        self.button.disabled = False


class MyApp(App):
    def build(self):
        return UI()


MyApp().run()
