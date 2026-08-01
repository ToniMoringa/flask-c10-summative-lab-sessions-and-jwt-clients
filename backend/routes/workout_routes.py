from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError
from models import db, Workout
from serializers import WorkoutSchema

workout_bp = Blueprint('workout', __name__)

@workout_bp.route('/workouts', methods=['GET'])
@jwt_required()
def get_workouts():
    current_user_id = get_jwt_identity()
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    pagination = Workout.query.filter_by(
        user_id=current_user_id
    ).order_by(Workout.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        "workouts": [w.to_dict() for w in pagination.items],
        "total_pages": pagination.pages,
        "current_page": pagination.page,
        "total_items": pagination.total
    }), 200

@workout_bp.route('/workouts', methods=['POST'])
@jwt_required()
def create_workout():
    current_user_id = get_jwt_identity()
    schema = WorkoutSchema()
    
    try:
        data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 422

    workout = Workout(
        title=data['title'],
        description=data.get('description'),
        category=data['category'],
        target_gender=data['target_gender'],
        duration_minutes=data['duration_minutes'],
        user_id=current_user_id
    )
    
    db.session.add(workout)
    db.session.commit()
    
    return jsonify(workout.to_dict()), 201

@workout_bp.route('/workouts/<int:workout_id>', methods=['PATCH'])
@jwt_required()
def update_workout(workout_id):
    current_user_id = get_jwt_identity()
    
    workout = Workout.query.filter_by(
        id=workout_id,
        user_id=current_user_id
    ).first()
    
    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    schema = WorkoutSchema(partial=True)
    try:
        data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 422

    for key, value in data.items():
        setattr(workout, key, value)
    
    db.session.commit()
    
    return jsonify(workout.to_dict()), 200

@workout_bp.route('/workouts/<int:workout_id>', methods=['DELETE'])
@jwt_required()
def delete_workout(workout_id):
    current_user_id = get_jwt_identity()
    
    workout = Workout.query.filter_by(
        id=workout_id,
        user_id=current_user_id
    ).first()
    
    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()
    
    return '', 204