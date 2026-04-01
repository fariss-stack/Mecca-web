from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# إنشاء قاعدة البيانات بالأعمدة اللي تظهر في صورتك
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_type TEXT,
            rating_value TEXT,
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    posts = [
        {'id': 1, 'title': 'مباريات الأسبوع'},
        {'id': 2, 'title': 'ساعة مع كتاب'},
        {'id': 3, 'title': 'مستقبل الـ AI'},
        {'id': 4, 'title': 'جلوبال ستريت'}
    ]
    return render_template('index.html', posts=posts)

@app.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    data = request.json
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        # هنا التعديل المهم: استخدمنا 'type' و 'rating' لتطابق الـ JavaScript في الصورة
        cursor.execute('''
            INSERT INTO feedback (question_type, rating_value, comment) 
            VALUES (?, ?, ?)
        ''', (data.get('type'), data.get('rating'), data.get('comment')))
        conn.commit()
        conn.close()
        return jsonify({"status": "success"})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)