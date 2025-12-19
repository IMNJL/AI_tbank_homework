# Python-скрипт для проверки расчётов

# Цены OpenAI API
PRICES = {
    "gpt4_input": 0.0015,  # $ за 1 токен (ввод)
    "gpt4_output": 0.002,  # $ за 1 токен (вывод)
    "dalle_image": 0.02,  # $ за 1 изображение
    "vlm_input": 0.0015,  # $ за 1 токен (ввод)
    "vlm_output": 0.002,  # $ за 1 токен (вывод)
    "vlm_image": 0.02,  # $ за 1 изображение
    "tts_symbol": 0.0004,  # $ за 1 символ
}

# Данные по нагрузке
USAGE = {
    "gpt4_tokens": 24523250,  # Токены для GPT-4 Turbo
    "dalle_images": 74400,  # Изображения для DALL-E
    "vlm_tokens": 6299250,  # Токены для VLM
    "vlm_images": 25197,  # Изображения для VLM
    "tts_symbols": 23600000,  # Символы для TTS
}

# Расчёт стоимости
costs = {
    "gpt4": {
        "input": USAGE["gpt4_tokens"] * PRICES["gpt4_input"],
        "output": USAGE["gpt4_tokens"] * PRICES["gpt4_output"],
    },
    "dalle": USAGE["dalle_images"] * PRICES["dalle_image"],
    "vlm": {
        "input": USAGE["vlm_tokens"] * PRICES["vlm_input"],
        "output": USAGE["vlm_tokens"] * PRICES["vlm_output"],
        "images": USAGE["vlm_images"] * PRICES["vlm_image"],
    },
    "tts": USAGE["tts_symbols"] * PRICES["tts_symbol"],
}

# Итоговая стоимость
final_cost = (
    costs["gpt4"]["input"] + costs["gpt4"]["output"] +
    costs["dalle"] +
    costs["vlm"]["input"] + costs["vlm"]["output"] + costs["vlm"]["images"] +
    costs["tts"]
)

# Вывод результатов
print("--- Расчёт стоимости ---")
print(f"GPT-4 Turbo: ${costs['gpt4']['input'] + costs['gpt4']['output']:.2f}")
print(f"DALL-E: ${costs['dalle']:.2f}")
print(f"VLM: ${costs['vlm']['input'] + costs['vlm']['output'] + costs['vlm']['images']:.2f}")
print(f"TTS: ${costs['tts']:.2f}")
print("-------------------------")
print(f"Итоговая стоимость: ${final_cost:.2f}")