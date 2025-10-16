import requests
from typing import Dict, List, Optional, Any

def products():
    url = "https://dummyjson.com/products"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        product_list = []
        products = data['products']
        for product in products:
            id = product['id']
            title = product['title']
            price = (product['price'] * 1500)
            category = product['category']
            description = product['description']
            stock = product['stock']
            # brand = product['brand']
            image = product['images'][0]
            product_list.append({
                'id': id,
                'title': title,
                'price': price,
                'category': category,
                'description': description,
                'stock': stock,
                # 'brand': brand,
                'image': image
            })
        return product_list
    

def product(id: int) -> Optional[Dict[str, Any]]:
    """Fetch a single product by ID and format it."""
    url = f"https://dummyjson.com/products/{id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        # safely parse fields
        try:
            price = float(data.get('price', 0)) * 1500
        except (ValueError, TypeError):
            price = 0

        images = data.get('images') or []
        image = images[0] if images else ""

        return {
            'id': data.get('id'),
            'title': data.get('title', 'Unknown'),
            'price': price,
            'category': data.get('category', 'Uncategorized'),
            'description': data.get('description', ''),
            'stock': int(data.get('stock', 0)),
            'image': image,
        }

    except requests.RequestException as e:
        print(f"Error fetching product {id}: {e}")
        return None