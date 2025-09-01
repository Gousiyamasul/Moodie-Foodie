from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin  # Import UserMixin

db = SQLAlchemy()

class User(db.Model, UserMixin):  # Inherit from UserMixin
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

class MoodFood(db.Model):
    __tablename__ = 'mood_food'
    
    id = db.Column(db.Integer, primary_key=True)
    mood = db.Column(db.String(50), nullable=False)
    food_recommendation = db.Column(db.String(1000), nullable=False)

    def get_recommendations(self):
        """Split the food recommendation string into a list."""
        return [item.strip() for item in self.food_recommendation.split('. ') if item]

def init_db():
    """Initialize the database and populate it with sample data if empty."""
    db.create_all()  # Create the tables based on the models
    if not MoodFood.query.first():  # Check if the table is empty
        example_data = [
            MoodFood(
                mood='happy', 
                food_recommendation=( 
                    'Fruits (like strawberries, bananas, and grapes): Bright, refreshing fruits ',
                    'tend to amplify a good mood and are naturally sweet. ',
                    'Dark Chocolate: Contains compounds that can boost serotonin and endorphins, enhancing the feeling of joy. ',
                    'Ice Cream: A common treat associated with happiness and celebrations. ',
                    'Pizza: Comfort food for many, often enjoyed in social settings, which can enhance positive feelings.'
                )
            ),
            MoodFood(
                mood='sad', 
                food_recommendation=( 
                    'Mac and Cheese: Warm, creamy, and nostalgic, it often provides emotional comfort. '
                    'Mashed Potatoes: Rich in carbohydrates, which can help increase serotonin levels. '
                    'Warm Soup: Soups, especially chicken or vegetable, provide comfort and warmth. '
                    'Oats: A fiber-rich, comforting breakfast option.'
                )
            ),
            MoodFood(
                mood='stressed', 
                food_recommendation=( 
                    'Avocados: Rich in healthy fats and potassium, which help lower blood pressure and alleviate stress. '
                    'Nuts (like almonds and walnuts): These contain magnesium, which helps regulate cortisol, the stress hormone. '
                    'Herbal Teas (like chamomile or green tea): Chamomile is calming, while green tea contains L-theanine, promoting relaxation.'
                )
            ),
            MoodFood(
                mood='relaxed', 
                food_recommendation=( 
                    'Herbal Teas (like chamomile or lavender): These teas help maintain a sense of calm. '
                    'Salmon: Rich in omega-3 fatty acids, which promote brain health and help maintain a calm mood. '
                    'Leafy Greens (like spinach or kale): High in magnesium and other nutrients that support relaxation. '
                    'Whole Grains (like quinoa or brown rice): Slow-releasing carbohydrates promote steady blood sugar and calm energy.'
                )
            )
        ]
        
        # Bulk insert sample data
        db.session.bulk_save_objects(example_data)
        db.session.commit()
        
        # Debugging: Print all data to confirm it's inserted
        all_data = MoodFood.query.all()
        for item in all_data:
            print(f'Mood: {item.mood}, Recommendations: {item.get_recommendations()}')

# Call the init_db function at the appropriate place in your application
