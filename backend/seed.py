from faker import Faker
from models import db, User, Workout
from app import create_app

fake = Faker()

def seed_database():
    """Create diverse users and workouts for testing."""
    app = create_app()
    with app.app_context():
        # Clear existing data 
        db.session.query(Workout).delete()
        db.session.query(User).delete()
        db.session.commit()

        # Create 5 users with inclusive gender preferences
        users = []
        genders = ['fem', 'masc', 'non-binary', 'prefer-not-to-say']
        
        for _ in range(5):
            user = User(
                username=fake.user_name(),
                gender_preference=fake.random_element(genders)
            )
            user.set_password('password123')  # Secure hashing
            db.session.add(user)
            users.append(user)
        
        db.session.commit()

        # Create 3-8 workouts per user based on their preference
        categories_fem = ['waist', 'butt', 'thighs', 'full-body']
        categories_masc = ['chest', 'arms', 'shoulders', 'full-body']
        categories_uni = ['cardio', 'yoga', 'stretching']
        
        for user in users:
            num_workouts = fake.random_int(min=3, max=8)
            
            for _ in range(num_workouts):
                if user.gender_preference == 'fem':
                    category = fake.random_element(categories_fem)
                    target = 'fem'
                elif user.gender_preference == 'masc':
                    category = fake.random_element(categories_masc)
                    target = 'masc'
                else:
                    category = fake.random_element(categories_uni)
                    target = 'unisex'
                
                workout = Workout(
                    title=f"{fake.catch_phrase()} Workout",
                    description=fake.text(max_nb_chars=200),
                    category=category,
                    target_gender=target,
                    duration_minutes=fake.random_int(min=15, max=90),
                    user_id=user.id
                )
                db.session.add(workout)
        
        db.session.commit()
        print(f"✪ ω ✪ Seeded {len(users)} users and {Workout.query.count()} workouts")

if __name__ == '__main__':
    seed_database()