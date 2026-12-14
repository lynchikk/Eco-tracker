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

def show_menu():
    print("\n🌱 --- EcoHabit Tracker --- 🌱")
        print("1. Отметить эко-привычку")
        print("2. Посмотреть статистику и баллы")
        print("3. Совет дня")
        print("4. Выйти")

def main():
    data = load_data()
    
    habits = {
        "1": ("Отказ от одноразового пластикового пакета", 10),
        "2": ("Использование многоразовой бутылки для воды", 5),
        "3": ("Сортировка мусора", 15),
        "4": ("Поездка на велосипеде или пешком вместо машины", 20)
    }

    while True:
        show_menu()
        choice = input("\nВыбери пункт меню (1-4): ").strip()
        
        if choice == "1":
            print("\nДоступные привычки:")
            for key, (name, pts) in habits.items():
                print(f"{key}. {name} (+{pts} очков)")
            
            hab_choice = input("Что ты сделал сегодня? (номер): ").strip()
            if hab_choice in habits:
                name, pts = habits[hab_choice]
                data["points"] += pts
                data["history"].append(name)
                save_data(data)
                print(f"✅ Отлично! Зачтено: '{name}'. Текущие эко-очки: {data['points']}")
            else:
                print("❌ Неверный выбор.")
                
        elif choice == "2":
            print(f"\n🏆 Твои эко-очки: {data['points']}")
            print(f"📜 Всего записей в истории: {len(data['history'])}")
            if data["history"]:
                print("Последние действия:")
                for item in data["history"][-5:]:
                    print(f" - {item}")
                    
        elif choice == "3":
            print("\n💡 Совет дня: Выключай воду пока чистишь зубы — это экономит до 10 литров воды за один раз!")
            
        elif choice == "4":
            print("До встречи! Береги планету 🌍")
            break
        else:
            print("❌ Пожалуйста, выбери пункт от 1 до 4.")

if __name__ == "__main__":
    main()
