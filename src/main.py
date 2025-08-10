from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
import json
import tempfile
import shutil

app = Flask(__name__)
app.secret_key = os.urandom(24)

# 管理员账号
ADMIN_USER = {
    'username': 'llh',
    'password': generate_password_hash('127127')
}

# 数据文件路径 - 使用绝对路径确保数据持久化
# 获取应用根目录的绝对路径
APP_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(APP_ROOT, '..', 'data')
DATA_FILE = os.path.join(DATA_DIR, 'chapters.json')

# 确保数据目录存在
os.makedirs(DATA_DIR, exist_ok=True)

# 初始化数据文件
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump([{
            'id': 1,
            'title': '第一章：建置沿革',
            'original': '华阳县，古梁州之域。周为蜀国地，秦属蜀郡。汉初置广汉郡，华阳县隶焉。东汉建安十九年，刘备定蜀，分广汉郡置梓潼郡，华阳县改隶梓潼郡。蜀汉延熙元年，复置广汉郡，华阳县仍隶广汉郡。西晋太康元年，改广汉郡为新都郡，华阳县隶新都郡。东晋永和三年，桓温平蜀，复置广汉郡，华阳县仍隶广汉郡。',
            'translation': '华阳县，古代属于梁州的地域。周朝时是蜀国的土地，秦朝时属于蜀郡管辖。汉朝初年设置广汉郡，华阳县隶属于广汉郡。东汉建安十九年，刘备平定蜀地，分割广汉郡设置梓潼郡，华阳县改为隶属梓潼郡。蜀汉延熙元年，重新设置广汉郡，华阳县仍然隶属广汉郡。西晋太康元年，改广汉郡为新都郡，华阳县隶属新都郡。东晋永和三年，桓温平定蜀地，重新设置广汉郡，华阳县仍然隶属广汉郡。',
            'notes': '梁州：古代九州之一，包括今四川、陕西南部、甘肃东南部等地区。蜀郡：秦朝设置的郡，治所在成都。广汉郡：汉朝设置的郡，治所在雒县（今广汉市）。梓潼郡：三国蜀汉时期设置的郡，治所在梓潼县。'
        }], f, ensure_ascii=False, indent=4)

# 加载章节数据
def load_chapters():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error loading chapters: {e}")
        # 如果文件不存在或损坏，返回默认数据
        return [{
            'id': 1,
            'title': '第一章：建置沿革',
            'original': '华阳县，古梁州之域。周为蜀国地，秦属蜀郡。汉初置广汉郡，华阳县隶焉。东汉建安十九年，刘备定蜀，分广汉郡置梓潼郡，华阳县改隶梓潼郡。蜀汉延熙元年，复置广汉郡，华阳县仍隶广汉郡。西晋太康元年，改广汉郡为新都郡，华阳县隶新都郡。东晋永和三年，桓温平蜀，复置广汉郡，华阳县仍隶广汉郡。',
            'translation': '华阳县，古代属于梁州的地域。周朝时是蜀国的土地，秦朝时属于蜀郡管辖。汉朝初年设置广汉郡，华阳县隶属于广汉郡。东汉建安十九年，刘备平定蜀地，分割广汉郡设置梓潼郡，华阳县改为隶属梓潼郡。蜀汉延熙元年，重新设置广汉郡，华阳县仍然隶属广汉郡。西晋太康元年，改广汉郡为新都郡，华阳县隶属新都郡。东晋永和三年，桓温平定蜀地，重新设置广汉郡，华阳县仍然隶属广汉郡。',
            'notes': '梁州：古代九州之一，包括今四川、陕西南部、甘肃东南部等地区。蜀郡：秦朝设置的郡，治所在成都。广汉郡：汉朝设置的郡，治所在雒县（今广汉市）。梓潼郡：三国蜀汉时期设置的郡，治所在梓潼县。'
        }]

# 保存章节数据
def save_chapters(chapters):
    try:
        # 创建备份
        backup_file = DATA_FILE + '.backup'
        if os.path.exists(DATA_FILE):
            shutil.copy2(DATA_FILE, backup_file)
        
        # 保存新数据
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(chapters, f, ensure_ascii=False, indent=4)
        
        print(f"Chapters saved successfully to {DATA_FILE}")
        
    except Exception as e:
        print(f"Error saving chapters: {e}")
        # 如果保存失败，尝试恢复备份
        backup_file = DATA_FILE + '.backup'
        if os.path.exists(backup_file):
            shutil.copy2(backup_file, DATA_FILE)
            print("Restored from backup")

@app.route('/')
def index():
    chapters = load_chapters()
    return render_template('index.html', chapters=chapters)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == ADMIN_USER['username'] and check_password_hash(ADMIN_USER['password'], password):
            session['logged_in'] = True
            return redirect(url_for('admin'))
        else:
            flash('用户名或密码错误', 'error')
    
    return render_template('login.html')

@app.route('/admin')
def admin():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    chapters = load_chapters()
    return render_template('admin.html', chapters=chapters)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('index'))

@app.route('/add_chapter', methods=['POST'])
def add_chapter():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    chapters = load_chapters()
    new_id = max(chapter['id'] for chapter in chapters) + 1 if chapters else 1
    
    new_chapter = {
        'id': new_id,
        'title': request.form.get('title'),
        'original': request.form.get('original'),
        'translation': request.form.get('translation'),
        'notes': request.form.get('notes')
    }
    
    chapters.append(new_chapter)
    save_chapters(chapters)
    return redirect(url_for('admin'))

@app.route('/edit_chapter/<int:chapter_id>', methods=['GET', 'POST'])
def edit_chapter(chapter_id):
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    chapters = load_chapters()
    chapter = next((c for c in chapters if c['id'] == chapter_id), None)
    
    if request.method == 'POST':
        chapter['title'] = request.form.get('title')
        chapter['original'] = request.form.get('original')
        chapter['translation'] = request.form.get('translation')
        chapter['notes'] = request.form.get('notes')
        save_chapters(chapters)
        return redirect(url_for('admin'))
    
    return render_template('edit_chapter.html', chapter=chapter)

@app.route('/delete_chapter/<int:chapter_id>')
def delete_chapter(chapter_id):
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    chapters = load_chapters()
    chapters = [c for c in chapters if c['id'] != chapter_id]
    save_chapters(chapters)
    return redirect(url_for('admin'))

@app.route('/upload_image', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return {'error': 'No file uploaded'}, 400
    
    file = request.files['image']
    if file.filename == '':
        return {'error': 'No selected file'}, 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join('static/uploads', filename)
        os.makedirs('static/uploads', exist_ok=True)
        file.save(filepath)
        return {'url': url_for('static', filename=f'uploads/{filename}')}
    
    return {'error': 'Invalid file type'}, 400

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'gif'}

@app.route("/update_chapter_order", methods=["POST"])
def update_chapter_order():
    if not session.get("logged_in"):
        return {"error": "Unauthorized"}, 401

    try:
        new_order_ids = request.json.get("chapter_ids")
        if not isinstance(new_order_ids, list):
            return {"error": "Invalid data format"}, 400

        chapters = load_chapters()
        # 创建一个字典，以便通过ID快速查找章节
        chapter_map = {chapter["id"]: chapter for chapter in chapters}
        
        # 根据新的顺序ID列表重新构建章节列表
        sorted_chapters = []
        for chapter_id in new_order_ids:
            if chapter_id in chapter_map:
                sorted_chapters.append(chapter_map[chapter_id])
            else:
                # 如果有ID不在现有章节中，可以根据需求选择处理方式
                # 这里选择忽略，或者返回错误
                print(f"Warning: Chapter ID {chapter_id} not found.")

        save_chapters(sorted_chapters)
        return {"success": True}, 200

    except Exception as e:
        return {"error": str(e)}, 500


if __name__ == '__main__':
    app.run()


