from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import string

positive_words = ["смачн", "привітн", "чудов", "швидк"]
negative_words = ["жахлив", "холодн", "повільн", "несмачн", "непривітн"]




reviews = [
    "Кава дуже смачна, а персонал привітний!",
    "Обслуговування повільне, кава холодна.",
    "Чудовий заклад, усе було швидко!",
    "Їжа була жахлива, а кава несмачна.",
    "Дуже затишне кафе, смачні десерти та чудова атмосфера!",
    "Офіціант привітний, замовлення принесли швидко.",
    "Прекрасна кава та чудовий сервіс!",
    "Кава несмачна, а ціни занадто високі.",
    "Столик брудний, а їжа холодна.",
    "Довго чекали замовлення, персонал непривітний."
]



labels = [
    "Позитивний",
    "Негативний",
    "Позитивний",
    "Негативний",
    "Позитивний",
    "Позитивний",
    "Позитивний",
    "Негативний",
    "Негативний",
    "Негативний"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(reviews)

model = MultinomialNB()
model.fit(X, labels)



predictions = model.predict(X)

for review, prediction in zip(reviews, predictions):
    print(f"Відгук: {review}")
    print(f"Прогноз моделі: {prediction}")
    print("-" * 40)






new_reviews = [
    "Кава була неймовірна, обов'язково повернуся!",
    "Офіціант хамив, а замовлення чекали годину."
]

new_X = vectorizer.transform(new_reviews)
new_predictions = model.predict(new_X)

for review, prediction in zip(new_reviews, new_predictions):
    print(f"Відгук: {review}")
    print(f"Прогноз моделі: {prediction}")



def classify_review(review):
    review = review.lower()
    review = review.translate(str.maketrans("", "", string.punctuation))
    words = review.split()
    found_negative = []

    # for word in words:
    #     for bad_word in negative_words:
    #         if bad_word in word:
    #             found_negative.append(word)


    # print("Слова у відгуку:", words)
    # print("Знайдені негативні слова:", found_negative)

    positive_count = 0
    negative_count = 0

    for word in words:
        for good_word in positive_words:
            if good_word in word:
                if not any(bad_word in word for bad_word in negative_words):
                    positive_count += 1

    for word in negative_words:
        if word in review:
            negative_count += 1
    # print("Позитивних збігів:", positive_count)
    # print("Негативних збігів:", negative_count)

    if positive_count > negative_count:
        return "Позитивний відгук"
    elif negative_count > positive_count:
        return "Негативний відгук"
    else:
        return "Невизначений відгук"



# перевіряємо роботу класифікатора



for review in reviews:
    result = classify_review(review)
    print(f"Відгук: {review}")
    print(f"Результат правил: {result}")
    print("-" * 40)


for review in new_reviews:
    result = classify_review(review)
    print(f"Відгук: {review}")
    print(f"Результат правил: {result}")
    print("-" * 40)


