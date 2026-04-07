# Mock data (simulating database)

def get_warehouses_by_company(company_id):
    return [
        {"id": 1, "name": "Main Warehouse"},
        {"id": 2, "name": "Secondary Warehouse"}
    ]


def get_inventory_by_warehouse(warehouse_id):
    return [
        {"product_id": 1, "quantity": 5},
        {"product_id": 2, "quantity": 50}
    ]


def get_product(product_id):
    products = {
        1: {"id": 1, "name": "Widget A", "sku": "WID-001", "threshold": 20},
        2: {"id": 2, "name": "Widget B", "sku": "WID-002", "threshold": 30}
    }
    return products.get(product_id)


def has_recent_sales(product_id):
    return True  # assume all have recent sales


def get_avg_daily_sales(product_id):
    return 2  # mock value


def get_supplier(product_id):
    return {
        "id": 101,
        "name": "Supplier Corp",
        "contact_email": "orders@supplier.com"
    }