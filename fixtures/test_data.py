from datetime import datetime, timedelta

TEST_PRODUCT = {
    'id': 1,
    'price': 299.99,
    'original_price': 399.99,
    'stock': 15,
    'rating': 4.5,
    'review_count': 328,
    'release_date': datetime(2024, 1, 15),
    'category': 'Electronics',
    'delivery_days': 3,
}

TEST_USER = {
    'name': 'محمد أحمد',
    'member_since': datetime(2023, 3, 15),
    'order_count': 42,
    'loyalty_points': 8750,
}
