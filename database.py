from models import db, MoodFood  # Ensure to import db and MoodFood from your models file

# Example data to populate the MoodFood table
EXAMPLE_DATA = [
    MoodFood(
        mood='happy', 
        food_recommendation=( 
            'Fruits (like strawberries, bananas, and grapes): Bright, refreshing fruits '
            'tend to amplify a good mood and are naturally sweet. '
            'Dark Chocolate: Contains compounds that can boost serotonin and endorphins, enhancing the feeling of joy. '
            'Ice Cream: A common treat associated with happiness and celebrations. '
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

def init_db():
    """Initialize the database and populate it with sample data if empty."""
    db.create_all()  # Create all tables based on the models defined

    if not MoodFood.query.first():  # Check if the MoodFood table is empty
        # Insert example data into the MoodFood table
        db.session.bulk_save_objects(EXAMPLE_DATA)
        
        try:
            db.session.commit()  # Commit the session to save changes to the database
        except Exception as e:
            db.session.rollback()  # Rollback in case of error
            print(f"Error occurred while committing to the database: {e}")
        
        # Debugging: Print all data to confirm it's inserted
        all_data = MoodFood.query.all()
        for item in all_data:
            print(f'Mood: {item.mood}, Recommendation: {item.food_recommendation}')

# Call init_db() when appropriate in your application to initialize the database
