import json
import os
import requests

DATA_FILE = "habits_data.json"
SERVER_URL = "http://127.0.0.1:8000"  # Адрес локального или удаленного сервера

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"username": "", "points": 0, "history": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def sync_with_server(username, points_added):
    """Отправляет очки на сервер и получает актуальный ранг"""
    try:
        response = requests.post(
            f"{SERVER_URL}/submit_score",
            json={"username": username, "points_to_add": points_added},
            timeout=3
        )
        if response.status_code == 200:
            res = response.json()
            print(f"🌐 Синхронизировано! Твой сетевой ранг: {res['rank']} (Всего: {res['total_points']})")
    except requests.exceptions.RequestException:
        print("⚠️ Сервер недоступен. Очки сохранены локально.")

def show_global_leaderboard():
    """Запрашивает таблицу лидеров с сервера"""
    try:
        response = requests.get(f"{SERVER_URL}/leaderboard", timeout=3)
        if response.status_code == 200:
            board = response.json()["leaderboard"]
            print("\n🏆 === ГЛОБАЛЬНЫЙ РЕЙТИНГ ИГРОКОВ === 🏆")
            for player in board:
                print(f"#{player['position']} | {player['username']} — {player['points']} очков [{player['rank']}]")
    except requests.exceptions.RequestException:
        print("❌ Не удалось подключиться к серверу рейтинга.")

# В основном цикле программы:
# 1. При первом запуске спрашиваем никнейм игрока и сохраняем в data["username"]
# 2. При выполнении привычки вызываем sync_with_server(data["username"], pts)
# 3. Добавляем пункт меню "Посмотреть таблицу лидеров", который вызывает show_global_leaderboard()
