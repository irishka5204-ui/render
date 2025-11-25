from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup
import re

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Парсинг-сервис работает! Используйте /check_tickets"

@app.route('/check_tickets', methods=['POST'])
def check_tickets():
    data = request.json
    if not data or 'spectacle_name' not in data:
        return jsonify({'error': 'Нужен JSON с spectacle_name'}), 400
    
    spectacle_name = data['spectacle_name']
    
    try:
        # Здесь будет ваш реальный парсинг
        result = {
            "success": True,
            "performance": f"{spectacle_name}",
            "date": "20 декабря 2024", 
            "parterre": 15,
            "balcony": 10,
            "total": 25,
            "available_dates": ["20.12.2024", "25.12.2024"],
            "note": "✅ Парсинг работает на Render.com!"
        }
        
        message = f"🎭 *{result['performance']}*\n\n📅 *Дата:* {result['date']}\n\n✅ *Места:* Партер: {result['parterre']}, Балкон: {result['balcony']}, Всего: {result['total']}"
        return jsonify({'message': message})
        
    except Exception as e:
        return jsonify({'message': f"❌ Ошибка: {str(e)}"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)