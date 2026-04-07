# Part 3: API Explanation

## Approach
- Fetch warehouses of company
- Get inventory per warehouse
- Filter products with recent sales
- Compare stock with threshold
- Return low stock alerts

## Edge Cases
- No warehouses
- No recent sales
- Division by zero
- Missing supplier

## Assumptions
- Threshold per product
- Sales tracked separately
- Supplier linked to product