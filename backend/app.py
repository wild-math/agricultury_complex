# --- Restore seed_users function ---
def seed_users():
    if not User.query.first():
        users = [
            User(login='agronom', fio='Ivanov Ivan Ivanovich', password_hash='agro123', role='agronom'),
            User(login='brigadir1', fio='Petrov Petr Petrovich', password_hash='brig1', role='brigadir'),
            User(login='brigadir2', fio='Sidorov Sidor Sidorovich', password_hash='brig2', role='brigadir'),
            User(login='brigadir3', fio='Kuznetsov Kuzma Kuzmich', password_hash='brig3', role='brigadir'),
        ]
        db.session.add_all(users)
        db.session.commit()
from datetime import date
from flask import Flask, request, jsonify
from models import db, User, Greenhouse, Crop, CropGreenhouse, Task
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/')
def index():
    return 'Backend is running!'

@app.route('/api/login', methods=['POST'])

def api_login():
    data = request.json
    login = data.get('login')
    password = data.get('password')
    user = User.query.filter_by(login=login, password_hash=password).first()
    if user:
        return jsonify({
            'success': True,
            'user_id': user.user_id,
            'fio': user.fio,
            'role': user.role
        })
    else:
        return jsonify({'success': False, 'error': 'Неверный логин или пароль'}), 401


# --- Add endpoint for updating task status ---
@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.json
    user_login = data.get('login')
    status = data.get('status')
    actual_date = data.get('actual_date')
    # Найти пользователя по логину
    user = User.query.filter_by(login=user_login).first()
    if not user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'success': False, 'error': 'Task not found'}), 404
    # Проверка: только назначенный бригадир может менять статус
    if task.assigned_to != user.user_id:
        return jsonify({'success': False, 'error': 'No permission'}), 403
    if status:
        task.status = status
    if actual_date:
        task.actual_date = date.fromisoformat(actual_date)
    db.session.commit()
    return jsonify({'success': True})
    data = request.json
    login = data.get('login')
    password = data.get('password')
    user = User.query.filter_by(login=login, password_hash=password).first()
    if user:
        return jsonify({
            'success': True,
            'user_id': user.user_id,
            'fio': user.fio,
            'role': user.role
        })
    else:
        return jsonify({'success': False, 'error': 'Неверный логин или пароль'}), 401

@app.route('/api/users', methods=['GET'])
def api_users():
    users = User.query.all()
    return jsonify([
        {
            'user_id': u.user_id,
            'login': u.login,
            'fio': u.fio,
            'role': u.role
        } for u in users
    ])

@app.route('/api/crops', methods=['GET'])
def get_crops():
    crops = Crop.query.all()
    result = []
    for c in crops:
        # Получаем номера теплиц, где растёт культура
        greenhouse_ids = [cg.greenhouse_id for cg in c.greenhouses]
        result.append({
            'crop_id': c.crop_id,
            'name': c.name,
            'latinName': c.latin_name,
            'description': c.description,
            'fertilizers': c.fertilizers,
            'wateringFrequency': c.watering_frequency,
            'fertilizingFrequency': c.fertilizing_frequency,
            'greenhouses': greenhouse_ids
        })
    return jsonify(result)

@app.route('/api/crops', methods=['POST'])
def add_crop():
    data = request.json
    role = data.get('role')
    if role != 'agronom':
        return jsonify({'success': False, 'error': 'No permission'}), 403
    name = data.get('name')
    latin_name = data.get('latinName')
    description = data.get('description')
    fertilizers = data.get('fertilizers')
    watering_frequency = data.get('wateringFrequency')
    fertilizing_frequency = data.get('fertilizingFrequency')
    greenhouse_ids = data.get('greenhouses', [])
    crop = Crop(
        name=name,
        latin_name=latin_name,
        description=description,
        fertilizers=fertilizers,
        watering_frequency=watering_frequency,
        fertilizing_frequency=fertilizing_frequency
    )
    db.session.add(crop)
    db.session.commit()
    # Добавляем связь с теплицами
    for gh_id in greenhouse_ids:
        db.session.add(CropGreenhouse(crop_id=crop.crop_id, greenhouse_id=gh_id))
    db.session.commit()
    return jsonify({'success': True, 'crop_id': crop.crop_id})

@app.route('/api/crops/<int:crop_id>', methods=['PUT'])
def edit_crop(crop_id):
    data = request.json
    role = data.get('role')
    if role != 'agronom':
        return jsonify({'success': False, 'error': 'No permission'}), 403
    crop = Crop.query.get(crop_id)
    if not crop:
        return jsonify({'success': False, 'error': 'Not found'}), 404
    crop.name = data.get('name')
    crop.latin_name = data.get('latinName')
    crop.description = data.get('description')
    crop.fertilizers = data.get('fertilizers')
    crop.watering_frequency = data.get('wateringFrequency')
    crop.fertilizing_frequency = data.get('fertilizingFrequency')
    # Обновляем связи с теплицами
    new_greenhouses = data.get('greenhouses', [])
    # Удаляем старые связи
    CropGreenhouse.query.filter_by(crop_id=crop_id).delete()
    # Добавляем новые связи
    for gh_id in new_greenhouses:
        db.session.add(CropGreenhouse(crop_id=crop_id, greenhouse_id=gh_id))
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/greenhouses', methods=['GET'])
def get_greenhouses():
    greenhouses = Greenhouse.query.all()
    result = []
    for g in greenhouses:
        result.append({
            'greenhouse_id': g.greenhouse_id,
            'crop_name': g.crop_name,
            'name': g.name,
            'description': g.description,
            'fertilizers': g.fertilizers,
            'wateringFrequency': g.watering_frequency,
            'fertilizingFrequency': g.fertilizing_frequency,
            'brigadir': g.brigadir
        })
    return jsonify(result)

@app.route('/api/greenhouses', methods=['POST'])
def add_greenhouse():
    data = request.json
    role = data.get('role')
    if role != 'agronom':
        return jsonify({'success': False, 'error': 'No permission'}), 403
    crop_name = data.get('crop_name')
    name = data.get('name')
    description = data.get('description')
    fertilizers = data.get('fertilizers')
    watering_frequency = data.get('wateringFrequency')
    fertilizing_frequency = data.get('fertilizingFrequency')
    brigadir = data.get('brigadir')
    gh = Greenhouse(
        crop_name=crop_name,
        name=name,
        description=description,
        fertilizers=fertilizers,
        watering_frequency=watering_frequency,
        fertilizing_frequency=fertilizing_frequency,
        brigadir=brigadir
    )
    db.session.add(gh)
    db.session.commit()
    # Найти пользователя-бригадира
    brigadir_user = User.query.filter_by(login=brigadir).first()
    if brigadir_user:
        from datetime import date
        from models import Task
        # Создать задачу "посев" для этой теплицы
        sow_task = Task(
            schedule_id=None,
            assigned_to=brigadir_user.user_id,
            status='запланировано',
            planned_date=date.today(),
            actual_date=None,
            greenhouse_id=gh.greenhouse_id
        )
        db.session.add(sow_task)
        db.session.commit()
    return jsonify({'success': True, 'greenhouse_id': gh.greenhouse_id})

@app.route('/api/greenhouses/<int:greenhouse_id>', methods=['PUT'])
def edit_greenhouse(greenhouse_id):
    data = request.json
    role = data.get('role')
    if role != 'agronom':
        return jsonify({'success': False, 'error': 'No permission'}), 403
    gh = Greenhouse.query.get(greenhouse_id)
    if not gh:
        return jsonify({'success': False, 'error': 'Not found'}), 404
    gh.crop_name = data.get('crop_name')
    gh.name = data.get('name')
    gh.description = data.get('description')
    gh.fertilizers = data.get('fertilizers')
    gh.watering_frequency = data.get('wateringFrequency')
    gh.fertilizing_frequency = data.get('fertilizingFrequency')
    gh.brigadir = data.get('brigadir')

    db.session.commit()
    return jsonify({'success': True})

    if not User.query.first():
        users = [
            User(login='agronom', fio='Ivanov Ivan Ivanovich', password_hash='agro123', role='agronom'),
            User(login='brigadir1', fio='Petrov Petr Petrovich', password_hash='brig1', role='brigadir'),
            User(login='brigadir2', fio='Sidorov Sidor Sidorovich', password_hash='brig2', role='brigadir'),
            User(login='brigadir3', fio='Kuznetsov Kuzma Kuzmich', password_hash='brig3', role='brigadir'),
        ]
        db.session.add_all(users)
        db.session.commit()

# --- Endpoint: get tasks for current brigadir ---
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    user_login = request.args.get('login')
    user = User.query.filter_by(login=user_login).first()
    if not user:
        return jsonify([])
    tasks = Task.query.filter_by(assigned_to=user.user_id).all()
    result = []
    for t in tasks:
        result.append({
            'task_id': t.task_id,
            'schedule_id': t.schedule_id,
            'greenhouse_id': getattr(t, 'greenhouse_id', None),
            'status': t.status,
            'planned_date': t.planned_date.isoformat() if t.planned_date else None,
            'actual_date': t.actual_date.isoformat() if t.actual_date else None
        })
    return jsonify(result)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_users()
    app.run(debug=True)
