import requests
import argparse
import csv
import os

def get_financial_products(api_url):
    response = requests.get(f"{api_url}/rest/Financial+Products+API/1.0.0/financial-products")
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Failed to fetch financial products: {response.status_code}")

def create_financial_product(api_url, product_data):
    response = requests.post(f"{api_url}/rest/Financial+Products+API/1.0.0/financial-products", json=product_data)
    if response.status_code == 201:
        return response.json()
    else:
        raise Exception(f"Failed to create financial product: {response.status_code}")

def load_products_from_csv(csv_file):
    """Load product data from CSV file"""
    if not os.path.exists(csv_file):
        raise Exception(f"CSV file not found: {csv_file}")
    
    products = []
    with open(csv_file, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            product = {
                'name': row.get('name'),
                'productType': row.get('productType'),
                'ticker': row.get('ticker'),
            }
            # Add optional fields if they have values
            if row.get('description'):
                product['description'] = row.get('description')
            if row.get('currency'):
                product['currency'] = row.get('currency')
            if row.get('riskProfile'):
                product['riskProfile'] = row.get('riskProfile')
            if row.get('issuer'):
                product['issuer'] = row.get('issuer')
            if row.get('minInvestment'):
                try:
                    product['minInvestment'] = float(row.get('minInvestment'))
                except ValueError:
                    pass
            
            products.append(product)
    
    return products

def create_products_from_csv(api_url, csv_file):
    """Create financial products from CSV file"""
    products = load_products_from_csv(csv_file)
    created_products = []
    
    for product in products:
        try:
            created = create_financial_product(api_url, product)
            created_products.append(created)
            print(f"✓ Created product: {product['name']} ({product['ticker']})")
        except Exception as e:
            print(f"✗ Failed to create {product['name']}: {str(e)}")
    
    return created_products
    


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test Financial Products API")
    parser.add_argument("--api-url", type=str, required=True, help="Base URL of the API")
    parser.add_argument("--create-from-csv", type=str, help="Path to CSV file with product data to create")
    parser.add_argument("--list-products", action="store_true", help="List all financial products")
    
    args = parser.parse_args()

    try:
        if args.create_from_csv:
            print(f"Loading products from CSV: {args.create_from_csv}")
            created = create_products_from_csv(args.api_url, args.create_from_csv)
            print(f"\nSuccessfully created {len(created)} products")
        
        if args.list_products or not args.create_from_csv:
            print("\nFetching all financial products...")
            products = get_financial_products(args.api_url)
            print(f"\nTotal Products: {len(products)}\n")
            for product in products:
                print(f"- {product['name']} ({product['ticker']})")
                if 'description' in product:
                    print(f"  Description: {product['description']}")
                print(f"  Type: {product['productType']}")
                print()
    except Exception as e:
        print(f"Error: {str(e)}")
