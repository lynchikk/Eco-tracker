import json
import os

DATA_FILE = "habits_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"points": 0, "history": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def get_user_rank(points):
    """Определяет звание пользователя в зависимости от набранных очков"""
    if points < 50:
        return "🌱 Эко-новичок"
    elif points < 150:
        return "🌿 Зелёный энтузиаст"
    elif points < 300:
        return "🌳 Защитник природы"
    else:
        return "🌍 Хранитель планеты"

def show_menu():
    print("\n🌱 --- EcoHabit Tracker --- 🌱")
    print("1. Отметить эко-привычку")
    print("2. Посмотреть статистику и звание")
    print("3. Посмотреть случайный эко-совет")
    print("4. История выполненных действий")
    print("5. Выйти")

def main():
    data = load_data()
    
    # Расширенный список привычек с категориями
    habits = {
        "1": ("Отказ от одноразового пакета", 10, "Потребление"),
        "2": ("Использование многоразовой бутылки/кружки", 10, "Потребление"),
        "3": ("Сортировка отходов (пластик/бумага/стекло)", 15, "Рециклинг"),
        "4": ("Поездка на велосипеде или пешком", 20, "Транспорт"),
        "5": ("Выключение лишнего света и приборов", 5, "Энергия"),
        "6": ("Покупка продуктов с локальным/эко-производством", 15, "Питание"),
        "7": ("Использование цифровых чеков вместо бумажных", 5, "Рециклинг")
    }

    # Расширенный пул советов
    tips = [
        "Выключай воду пока чистишь зубы — это экономит до 10 литров за раз!",
        "Используй шоппер или рюкзак вместо покупки нового пластикового пакета в магазине.",
        "Отказ от режима ожидания (standby) на технике снижает счета за электричество.",
        "Одежда из секонд-хенда или винтаж значительно снижает углеродный след.",
        "Многоразовая бутылка для воды окупается за пару недель и спасает планету от пластика."
    ]

    while True:
        show_menu()
        choice = input("\nВыбери пункт меню (1-5): ").strip()
        
        if choice == "1":
            print("\n📌 Доступные привычки:")
            for key, (name, pts, category) in habits.items():
                print(f"{key}. [{category}] {name} (+{pts} очков)")
            
            hab_choice = input("Что ты сделал сегодня? (номер): ").strip()
            if hab_choice in habits:
                name, pts, _ = habits[hab_choice]
                data["points"] += pts
                data["history"].append(name)
                save_data(data)
                
                rank = get_user_rank(data["points"])
                print(f"✅ Отлично! Зачтено: '{name}'. Твои эко-очки: {data['points']}")
                print(f"⭐ Текущий статус: {rank}")
            else:
                print("❌ Неверный выбор. Попробуй еще раз.")
                
        elif choice == "2":
            rank = get_user_rank(data["points"])
            print(f"\n📊 Твоя статистика:")
            print(f"🏆 Эко-очки: {data['points']}")
            print(f"🎖️ Твой ранг: {rank}")
            print(f"📜 Всего полезных дел совершено: {len(data['history'])}")
            
        elif choice == "3":
            import random
            print(f"\n💡 Совет дня: {random.choice(tips)}")
            
        elif choice == "4":
            print("\n📜 История последних действий:")
            if data["history"]:
                for i, item in enumerate(data["history"][-10:], 1):
                    print(f" {i}. {item}")
            else:
                print(" Пока пусто. Отметь свою первую привычку!")
                
        elif choice == "5":
            print("До встречи! Спасибо, что делаешь мир лучше 🌍")
            break
        else:
            print("❌ Пожалуйста, выбери пункт от 1 до 5.")

if __name__ == "__main__":
    main()
