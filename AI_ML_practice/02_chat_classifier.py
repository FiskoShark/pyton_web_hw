from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = [
    # Навчання
    "Завтра контрольна з математики, треба підготуватися.",
    "Поясніть, будь ласка, як розв'язати це рівняння.",
    "Сьогодні вивчали нову тему з історії.",
    "Хто має конспект останньої лекції?",
    "Допоможіть підготуватися до іспиту з англійської.",

    # Розваги
    "Хто хоче сьогодні піти в кіно?",
    "Я знайшов дуже смішне відео!",
    "Порадьте цікавий серіал на вихідні.",
    "Давайте зіграємо разом у комп'ютерну гру.",
    "Цими вихідними планую піти на концерт.",

    # Спам
    "Вітаємо! Ви виграли мільйон гривень, заберіть приз!",
    "Отримайте кредит без відмови прямо зараз!",
    "Тільки сьогодні! Купуйте товар зі знижкою 99 відсотків!",
    "Натисніть на посилання та отримайте подарунок безкоштовно!",
    "Ви стали переможцем розіграшу, надішліть дані картки.",

    # Оголошення
    "Увага! Завтра заняття розпочнуться о 10:00.",
    "Повідомляємо про зміну розкладу на наступний тиждень.",
    "Нагадуємо, що реєстрація на захід завершується сьогодні.",
    "У п'ятницю відбудеться загальні збори групи.",
    "Бібліотека буде зачинена на ремонт до понеділка."
]

labels = [
    "навчання", "навчання", "навчання", "навчання", "навчання",
    "розваги", "розваги", "розваги", "розваги", "розваги",
    "спам", "спам", "спам", "спам", "спам",
    "оголошення", "оголошення", "оголошення", "оголошення", "оголошення"
]



vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)

test_messages = [
    "Хто знає, коли буде наступна лекція?",
    "Порадьте хороший фільм на вечір.",
    "Ви виграли подарунок! Натисніть сюди!",
    "Завтра змінюється розклад занять."
]

test_X = vectorizer.transform(test_messages)
predictions = model.predict(test_X)

for message, prediction in zip(test_messages, predictions):
    print(f"Повідомлення: {message}")
    print(f"Категорія: {prediction}")
    print("-" * 40)


education_words = ["лекція", "іспит", "контрольна", "рівняння", "конспект"]
entertainment_words = ["кіно", "відео", "серіал", "гра", "концерт"]
spam_words = ["виграли", "кредит", "знижкою", "безкоштовно", "подарунок"]
announcement_words = ["увага", "розклад", "реєстрація", "збори", "зачинена"]



def classify_message(message):
    message = message.lower()

    if any(word in message for word in spam_words):
        return "спам"
    elif any(word in message for word in education_words):
        return "навчання"
    elif any(word in message for word in entertainment_words):
        return "розваги"
    elif any(word in message for word in announcement_words):
        return "оголошення"
    else:
        return "невизначено"



print("\n--- Результати класифікатора правил ---")

for message in test_messages:
    result = classify_message(message)
    print(f"Повідомлення: {message}")
    print(f"Категорія за правилами: {result}")
    print("-" * 40)




print("\n--- Порівняння моделі та правил ---")


for message, model_result in zip(test_messages, predictions):
    rules_result = classify_message(message)

    print(f"Повідомлення: {message}")
    print(f"Модель: {model_result}")
    print(f"Правила: {rules_result}")

    if model_result == rules_result:
        print("Результати збігаються")
    else:
        print("Результати відрізняються")

    print("-" * 40)


