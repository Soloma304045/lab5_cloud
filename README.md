
# Bike Sharing Prediction API

## Описание проекта

Проект прогнозирует количество почасовых аренд велосипедов на основе погодных и временных характеристик.

Лабораторная работа №5. Вариант 20.

## Используемые технологии

- Python
- Google Colab
- Cloudflare R2
- boto3
- pandas
- scikit-learn
- FastAPI
- Uvicorn
- GitHub

## Датасет

Bike Sharing Dataset (UCI Machine Learning Repository).

Исходный файл хранится в Cloudflare R2:
`datasets/hour.csv`.

## Модель

Используется Gradient Boosting Regressor.

Целевая переменная: `cnt` — количество аренд велосипедов.

Признаки:
- season
- yr
- mnth
- hr
- holiday
- weekday
- workingday
- weathersit
- temp
- atemp
- hum
- windspeed

Результаты на случайной тестовой выборке (20%):

- RMSE: 86.82
- MAE: 63.65
- R²: 0.7619

## Хранение модели

Обученная модель хранится в приватном бакете Cloudflare R2:

`models/bike_model.joblib`

Метаданные:

`models/metadata.json`

API загружает модель из R2 при запуске.

## Запуск приложения

Установить зависимости:

```bash
pip install -r requirements.txt
