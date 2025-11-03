sales_data = [
    {'product': 'Laptop', 'q1': 150, 'q2': 180, 'q3': 160, 'q4': 200},
    {'product': 'Mouse', 'q1': 300, 'q2': 280, 'q3': 320, 'q4': 350},
    {'product': 'Keyboard', 'q1': 200, 'q2': 190, 'q3': 210, 'q4': 230},
    {'product': 'Monitor', 'q1': 80, 'q2': 95, 'q3': 85, 'q4': 110},
    {'product': 'Headphones', 'q1': 120, 'q2': 140, 'q3': 130, 'q4': 160}
]

annual_sales = [{'product': p['product'], 'total_sales': p['q1'] + p['q2'] + p['q3'] + p['q4']} for p in sales_data]

print("Annual Sales Totals:")
for item in annual_sales:
    print(f"  {item['product']}: {item['total_sales']} units")



high_performers = [p['product'] for p in annual_sales if p['total_sales'] > 600]

print("High-Performing Products (>600 units):")
for product in high_performers:
    print(f"  {product}")