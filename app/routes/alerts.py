from fastapi import APIRouter, HTTPException
from app.services.inventory_service import *

router = APIRouter()

@router.get("/api/companies/{company_id}/alerts/low-stock")
def get_low_stock_alerts(company_id: int):
    alerts = []

    warehouses = get_warehouses_by_company(company_id)

    if not warehouses:
        raise HTTPException(status_code=404, detail="Company not found")

    for warehouse in warehouses:
        inventory_items = get_inventory_by_warehouse(warehouse["id"])

        for item in inventory_items:
            product = get_product(item["product_id"])

            if not has_recent_sales(product["id"]):
                continue

            threshold = product["threshold"]
            current_stock = item["quantity"]

            if current_stock < threshold:
                supplier = get_supplier(product["id"])

                avg_sales = get_avg_daily_sales(product["id"])
                days_until_stockout = (
                    current_stock // avg_sales if avg_sales > 0 else None
                )

                alerts.append({
                    "product_id": product["id"],
                    "product_name": product["name"],
                    "sku": product["sku"],
                    "warehouse_id": warehouse["id"],
                    "warehouse_name": warehouse["name"],
                    "current_stock": current_stock,
                    "threshold": threshold,
                    "days_until_stockout": days_until_stockout,
                    "supplier": supplier
                })

    return {
        "alerts": alerts,
        "total_alerts": len(alerts)
    }