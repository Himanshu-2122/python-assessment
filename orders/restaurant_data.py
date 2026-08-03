MENU_TYPES = [
    "Food",
    "Drinks",
]

CATEGORIES = [
    {"name": "Starters", "menu_type": "Food"},
    {"name": "Soft Drinks", "menu_type": "Drinks"},
    {"name": "Mains", "menu_type": "Food"},
    {"name": "Desserts", "menu_type": "Drinks"},
    {"name": "Hot Drinks", "menu_type": "Drinks"},
]

MENU_ITEMS = [
    {
        "item_name": "Item1",
        "category": "Starters",
        "has_size": True,
        "small_price": 1.50,
        "large_price": 2.50,
        "regular_price": None,
    },
    {
        "item_name": "Item2",
        "category": "Starters",
        "has_size": False,
        "regular_price": 3.00,
        "small_price": None,
        "large_price": None,
    },
    {
        "item_name": "Item3",
        "category": "Soft Drinks",
        "has_size": False,
        "regular_price": 2.50,
        "small_price": None,
        "large_price": None,
    },
    {
        "item_name": "Item4",
        "category": "Soft Drinks",
        "has_size": False,
        "regular_price": 1.50,
        "small_price": None,
        "large_price": None,
    },
    {
        "item_name": "Item5",
        "category": "Soft Drinks",
        "has_size": False,
        "regular_price": 1.00,
        "small_price": None,
        "large_price": None,
    },
    {
        "item_name": "Item6",
        "category": "Mains",
        "has_size": True,
        "small_price": 2.50,
        "large_price": 3.60,
        "regular_price": None,
    },
    {
        "item_name": "Item7",
        "category": "Mains",
        "has_size": False,
        "regular_price": 2.50,
        "small_price": None,
        "large_price": None,
    },
    {
        "item_name": "Item8",
        "category": "Desserts",
        "has_size": True,
        "small_price": 3.75,
        "large_price": 6.50,
        "regular_price": None,
    },
    {
        "item_name": "Item9",
        "category": "Desserts",
        "has_size": False,
        "regular_price": 1.50,
        "small_price": None,
        "large_price": None,
    },
    {
        "item_name": "Item10",
        "category": "Hot Drinks",
        "has_size": False,
        "regular_price": 2.00,
        "small_price": None,
        "large_price": None,
    },
]

ORDERS = [
    {
        "id": 10,
        "order_date": "2025-10-01",
        "status": "Completed",
    },
    {
        "id": 11,
        "order_date": "2025-10-01",
        "status": "Completed",
    },
    {
        "id": 12,
        "order_date": "2025-10-01",
        "status": "Completed",
    },
    {
        "id": 13,
        "order_date": "2025-10-01",
        "status": "Completed",
    },
    {
        "id": 14,
        "order_date": "2025-10-01",
        "status": "Completed",
    },
]

ORDER_ITEMS = [
    {
        "order_id": 10,
        "menu_item": "Item2",
        "size": None,
        "price": 2.50,
        "qty": 1,
        "total": 2.50,
    },
    {
        "order_id": 10,
        "menu_item": "Item3",
        "size": None,
        "price": 1.50,
        "qty": 2,
        "total": 3.00,
    },
    {
        "order_id": 10,
        "menu_item": "Item1",
        "size": "Small",
        "price": 3.75,
        "qty": 1,
        "total": 3.75,
    },
]