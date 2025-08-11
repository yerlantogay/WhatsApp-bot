import google.generativeai as genai
import time

# Настройка API Gemini
genai.configure(api_key="AIzaSyCpWZht_rvsHonPlqKLfNI-FPlkCao1_D8")  # замени на свой актуальный ключ

model = genai.GenerativeModel("gemini-1.5-flash")  # Лёгкая версия модели

# Предопределённые ответы для понятных интентов
RESPONSES = {
    "greeting": "Здравствуйте! 👋 Чем могу помочь?",
    "price_inquiry": "Пожалуйста, уточните, на какой товар вас интересует цена?",
    "delivery_info": "Мы доставляем по Казахстану. Уточните ваш город.",
    "size_inquiry": "Какая модель вас интересует? Мы подскажем доступные размеры.",
    "color_inquiry": "Пожалуйста, напишите, какую модель вы смотрите — уточним доступные цвета.",
    "return_info": "Возврат и обмен возможны в течение 7 дней при сохранении бирки и упаковки.",
    "order_intent": "Отлично! Напишите, пожалуйста, название товара, размер и город доставки.",
}

# Инструкция для ИИ
system_prompt = (
    "Ты онлайн-консультант интернет-магазина одежды. "
    "Ты отвечаешь только на вопросы о товарах, ценах, размерах, доставке, оформлении заказа. "
    "Ты понимаешь русский и казахский язык, даже с ошибками. "
    "Если клиент пишет не по теме — ответь вежливо: "
    "'Извините, мы — онлайн-магазин одежды. Пожалуйста, задайте вопрос по теме покупок.' "
    "Отвечай кратко и вежливо. Не извиняйся лишний раз. Пиши просто и понятно."
)

def get_response(intent, user_message):
    # Шаблонные ответы, если интент распознан
    if intent in RESPONSES:
        return RESPONSES[intent]

    # Запрос к Gemini
    try:
        print("➡️ Отправляется в Gemini:", user_message)
        time.sleep(1.5)  # защита от лимита 15 запросов/мин
        response = model.generate_content(
            [
                {"role": "user", "parts": [user_message]},
                {"role": "model", "parts": [system_prompt]},
            ]
        )
        answer = response.text.strip()
        print("⬅️ Ответ Gemini:", answer)
        return answer
    except Exception as e:
        print("❌ Ошибка Gemini:", e)
        return "Извините, произошла ошибка. Пожалуйста, повторите позже."

