
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import numpy as np

# власний набір даних
X = np.array([
    [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13], [14], [15]
])

# 0 -> не ok
# 1 -> ok
y = np.array([0,0,0,0,0,0,1,1,1,1,1,1,1,1,1])

# ---        ---         навчання    ---         --- #
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
# 0.2 = 20% даних на тестування інше навчання
# 42 = випадковий поділ для повторного результату при запуску

# модель + навчання
model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)

print("Точність на тестовій вибірці: ", model.score(X_test, y_test))
print("Точність на навчальній вибірці: ", model.score(X_train, y_train))

# прогноз для нового студента
predict = model.predict([[10]])

if predict[0] == 1:
    print("Прогноз: Студент отримає позитивну оцінку")
else:
    print("Прогноз: Студент не отримає позитивну оцінку")



