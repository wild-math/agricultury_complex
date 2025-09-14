from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(50), unique=True, nullable=False)
    fio = db.Column(db.String(100), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)

class Crop(db.Model):
    __tablename__ = 'crops'
    crop_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    latin_name = db.Column(db.String(100))
    description = db.Column(db.Text)
    fertilizers = db.Column(db.Text)
    watering_frequency = db.Column(db.String(100))
    fertilizing_frequency = db.Column(db.String(100))
    greenhouses = db.relationship('CropGreenhouse', back_populates='crop')

class Greenhouse(db.Model):
    __tablename__ = 'greenhouses'
    greenhouse_id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(100))
    name = db.Column(db.String(100))
    description = db.Column(db.Text)
    fertilizers = db.Column(db.Text)
    watering_frequency = db.Column(db.String(100))
    fertilizing_frequency = db.Column(db.String(100))
    brigadir = db.Column(db.String(100))
    crops = db.relationship('CropGreenhouse', back_populates='greenhouse')

class Fertilizer(db.Model):
    __tablename__ = 'fertilizers'
    fertilizer_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class CropFertilizer(db.Model):
    __tablename__ = 'cropfertilizers'
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.crop_id'), primary_key=True)
    fertilizer_id = db.Column(db.Integer, db.ForeignKey('fertilizers.fertilizer_id'), primary_key=True)

class Schedule(db.Model):
    __tablename__ = 'schedules'
    schedule_id = db.Column(db.Integer, primary_key=True)
    greenhouse_id = db.Column(db.Integer, db.ForeignKey('greenhouses.greenhouse_id'))
    work_type = db.Column(db.String(20), nullable=False)
    planned_date = db.Column(db.Date, nullable=False)

class Task(db.Model):
    __tablename__ = 'tasks'
    task_id = db.Column(db.Integer, primary_key=True)
    schedule_id = db.Column(db.Integer, db.ForeignKey('schedules.schedule_id'))
    assigned_to = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    status = db.Column(db.String(20), default='запланировано')
    planned_date = db.Column(db.Date, nullable=False)
    actual_date = db.Column(db.Date)

class Resource(db.Model):
    __tablename__ = 'resources'
    resource_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class TaskResource(db.Model):
    __tablename__ = 'taskresources'
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.task_id'), primary_key=True)
    resource_id = db.Column(db.Integer, db.ForeignKey('resources.resource_id'), primary_key=True)
    amount = db.Column(db.Numeric(10,2))
    unit = db.Column(db.String(20))

class Harvest(db.Model):
    __tablename__ = 'harvest'
    harvest_id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.task_id'))
    amount = db.Column(db.Numeric(10,2))
    unit = db.Column(db.String(20))

class CropGreenhouse(db.Model):
    __tablename__ = 'crop_greenhouse'
    id = db.Column(db.Integer, primary_key=True)
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.crop_id'))
    greenhouse_id = db.Column(db.Integer, db.ForeignKey('greenhouses.greenhouse_id'))
    crop = db.relationship('Crop', back_populates='greenhouses')
    greenhouse = db.relationship('Greenhouse', back_populates='crops')
