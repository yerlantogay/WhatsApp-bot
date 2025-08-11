import re

def recognize_intent(message):
    message = message.lower().strip()
    if re.search(r"\b(привет|здравствуйте|салам|добрый день|хай|сәлем)\b", message):
        return "greeting"

    if "цена" in message or "стоимость" in message or "сколько стоит" in message or "бағасы" in message or "канша турады" in message or "бағасы неше" in message or "багасы кандай" in message:
        return "price_inquiry"

    if "размер" in message or "размеры" in message or "какой размер" in message or "өлшем" in message:
        return "size_inquiry"

    if "цвет" in message or "есть в" in message:
        return "color_inquiry"

    if "доставка" in message or "қашан жетеді" in message or "доставить" in message or "даставка" in message or "доставка бар ма" in message:
        return "delivery_info"

    if "возврат" in message or "обмен" in message:
        return "return_info"

    if "оформить" in message or "купить" in message or "хочу заказать" in message or "аламын" in message or "сатып аламын" in message:
        return "order_intent"

    return "unknown"