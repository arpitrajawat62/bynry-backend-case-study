# Part 2: Database Design

## Schema

- Company(id, name)
- Warehouse(id, company_id, name)
- Product(id, name, sku UNIQUE, price, is_bundle)
- Inventory(product_id, warehouse_id, quantity)
- Supplier(id, name, contact_email)
- ProductSupplier(product_id, supplier_id)
- InventoryLog(product_id, warehouse_id, change, timestamp)

## Missing Requirements
- Can product have multiple suppliers?
- What is "recent sales activity"?
- Are backorders allowed?

## Decisions
- Separate inventory table → multi-warehouse support
- SKU unique → avoids duplication
- Inventory logs → track changes