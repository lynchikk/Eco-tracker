from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="EcoHabit Multiplayer Server")

# Временная база данных в памяти (в будущем можно заменить на SQLite или PostgreSQL)
leaderboard_db = {
    "EcoHero": 320,
    "GreenNinja": 180,
    "Alex_Eco": 95
}

class ScoreUpdate(BaseModel):
    username: str
    points_to_add: int

def calculate_rank(points: int) -> str:
    if points < 50:
        return "🌱 Эко-новичок"
    elif points < 150:
        return "🌿 Зелёный энтузиаст"
    elif points < 300:
        return "🌳 Защитник природы"
    else:
        return "🌍 Хранитель планеты"

@app.post("/submit_score")
def submit_score(data: ScoreUpdate):
    current = leaderboard_db.get(data.username, 0)
    new_total = current + data.points_to_add
    leaderboard_db[data.username] = new_total
    
    return {
        "username": data.username,
        "total_points": new_total,
        "rank": calculate_rank(new_total)
    }

@app.get("/leaderboard")
def get_leaderboard():
    # Сортируем игроков по убыванию очков
    sorted_players = sorted(leaderboard_db.items(), key=lambda x: x[1], reverse=True)
    result = []
    for position, (user, pts) in enumerate(sorted_players, 1):
        result.append({
            "position": position,
            "username": user,
            "points": pts,
            "rank": calculate_rank(pts)
        })
    return {"leaderboard": result}
