def convert_rating(classes):
    ratings={
        "One":1,
        "Two":2,
        "Three":3,
        "Four":4,
        "Five":5
    }
    
    for cls in classes:
        if cls in ratings:
            return ratings[cls]
    return 0