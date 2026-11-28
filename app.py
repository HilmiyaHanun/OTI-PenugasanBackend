from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import timedelta
import os
import secrets

app = Flask(__name__)

database_url = os.getenv("DATABASE_URL", "sqlite:///tasks.db")

if database_url.startswith("postgres://"):
    database_url = database_url.replace(
        "postgres://", "postgresql://", 1
    )

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_pre_ping": True,
    "pool_recycle": 300
}
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv(
    "JWT_SECRET_KEY", secrets.token_hex(32)
)
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)

db = SQLAlchemy(app)
jwt = JWTManager(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    matKul = db.Column(db.String(100), nullable=False)
    sisaHari = db.Column(db.Integer, nullable=False)
    prioritas = db.Column(db.String(20), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)


def levelPrioritas(sisaHari):
    if sisaHari <= 1:
        return "URGENT"
    elif sisaHari <= 3:
        return "HIGH"
    elif sisaHari <= 6:
        return "MEDIUM"
    return "LOW"


def formatTask(task):
    return {
        "id": task.id,
        "matKul": task.matKul,
        "sisaHari": task.sisaHari,
        "prioritas": task.prioritas
    }


@app.route("/")
def home():
    return jsonify({"message": "Task Management API is running!"})


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    if not isinstance(username, str) or not username.strip():
        return jsonify({"message": "Username wajib diisi"}), 400

    if not isinstance(password, str) or len(password) < 8:
        return jsonify({"message": "Password minimal 8 karakter"}), 400

    username = username.strip()

    if User.query.filter_by(username=username).first():
        return jsonify({"message": "Username sudah digunakan"}), 409

    user = User(
        username=username,
        password=generate_password_hash(password)
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Registrasi berhasil"}), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    if not isinstance(username, str) or not isinstance(password, str):
        return jsonify({"message": "Username dan password wajib diisi"}), 400

    user = User.query.filter_by(username=username.strip()).first()

    if not user or not check_password_hash(user.password, password):
        return jsonify({"message": "Username atau password salah"}), 401

    token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login berhasil",
        "access_token": token
    }), 200


@app.route("/tasks", methods=["POST"])
@jwt_required()
def tambahTugas():
    data = request.get_json(silent=True) or {}
    matKul = data.get("matKul")
    sisaHari = data.get("sisaHari")

    if not isinstance(matKul, str) or not matKul.strip():
        return jsonify({"message": "Nama mata kuliah wajib diisi"}), 400

    if isinstance(sisaHari, bool) or not isinstance(sisaHari, int) or sisaHari < 0:
        return jsonify({"message": "Sisa hari harus berupa angka >= 0"}), 400

    task = Task(
        matKul=matKul.strip(),
        sisaHari=sisaHari,
        prioritas=levelPrioritas(sisaHari),
        user_id=int(get_jwt_identity())
    )
    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Tugas berhasil ditambahkan",
        "task": formatTask(task)
    }), 201


@app.route("/tasks", methods=["GET"])
@jwt_required()
def lihatTugas():
    user_id = int(get_jwt_identity())
    tasks = Task.query.filter_by(user_id=user_id).all()

    urutan = {"URGENT": 1, "HIGH": 2, "MEDIUM": 3, "LOW": 4}
    tasks.sort(key=lambda task: (urutan[task.prioritas], task.sisaHari))

    return jsonify([formatTask(task) for task in tasks]), 200


@app.route("/tasks/<int:task_id>", methods=["GET"])
@jwt_required()
def detailTugas(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=int(get_jwt_identity())
    ).first()

    if not task:
        return jsonify({"message": "Tugas tidak ditemukan"}), 404

    return jsonify(formatTask(task)), 200


@app.route("/tasks/<int:task_id>", methods=["PUT"])
@jwt_required()
def ubahTugas(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=int(get_jwt_identity())
    ).first()

    if not task:
        return jsonify({"message": "Tugas tidak ditemukan"}), 404

    data = request.get_json(silent=True) or {}

    if "matKul" in data:
        if not isinstance(data["matKul"], str) or not data["matKul"].strip():
            return jsonify({"message": "Nama mata kuliah tidak valid"}), 400
        task.matKul = data["matKul"].strip()

    if "sisaHari" in data:
        hari = data["sisaHari"]
        if isinstance(hari, bool) or not isinstance(hari, int) or hari < 0:
            return jsonify({"message": "Sisa hari tidak valid"}), 400
        task.sisaHari = hari
        task.prioritas = levelPrioritas(hari)

    db.session.commit()

    return jsonify({
        "message": "Tugas berhasil diperbarui",
        "task": formatTask(task)
    }), 200


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
@jwt_required()
def hapusTugas(task_id):
    task = Task.query.filter_by(
        id=task_id,
        user_id=int(get_jwt_identity())
    ).first()

    if not task:
        return jsonify({"message": "Tugas tidak ditemukan"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Tugas berhasil dihapus"}), 200


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
