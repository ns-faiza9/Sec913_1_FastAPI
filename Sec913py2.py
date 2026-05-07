# SEC 9 JSON

products = [
    {"id": 6551, "name": "Laptop", "price": 99000},
    {"id": 2646, "name": "Smartphone", "price": 49000},
    {"id": 3843, "name": "Tablet", "price": 29000},        
    {"id": 4463, "name": "Headphones", "price": 5000},
    {"id": 5678, "name": "Smartwatch", "price": 2500},
    {"id": 6789, "name": "Camera", "price": 25000},
    {"id": 7890, "name": "Printer", "price": 12000},
    {"id": 8901, "name": "Monitor", "price": 20000},
    {"id": 9012, "name": "Keyboard", "price": 3000},
    {"id": 6546, "name": "Mouse", "price": 1500},
    {"id": 9756, "name": "External Hard Drive", "price": 9500},
    {"id": 2545, "name": "USB Flash Drive", "price": 1000},
    {"id": 7684, "name": "Router", "price": 7000},
    {"id": 5843, "name": "Speakers", "price": 4000},
    {"id": 6744, "name": "Webcam", "price": 3500},
]

#define range
min_price = int(input("Enter minimum price: "))
max_price = int(input("Enter maximum price: "))

#filter products 
filtered = [p for p in products if min_price <= p["price"] <= max_price ]

#sort by price(ascending)
sorted_products = sorted(filtered, key = lambda x: x["price"])

#display results
for p in sorted_products:
    print(p["name"] ,"-" ,p["price"])

