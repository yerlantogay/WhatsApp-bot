import google.generativeai as genai

genai.configure(api_key="AIzaSyCpWZht_rvsHonPlqKLfNI-FPlkCao1_D8")  # вставь свой API-ключ

model = genai.GenerativeModel("gemini-pro")

system_prompt = "Ты — помощник. Отвечай кратко и понятно."

chat = model.start_chat(history=[
    {"role": "system", "parts": [system_prompt]}
])

try:
    response = chat.send_message("Привет, что ты умеешь?")
    print("Ответ Gemini:\n", response.text)
except Exception as e:
    print("Ошибка Gemini:\n", e)
