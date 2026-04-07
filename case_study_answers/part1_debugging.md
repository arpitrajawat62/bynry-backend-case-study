# Part 1: Code Review & Debugging

## Issues
- No input validation
- No transaction handling
- SKU uniqueness not enforced
- No error handling
- Product tied to single warehouse (wrong logic)

## Impact
- API crashes on bad input
- Partial data saved
- Duplicate SKUs
- Data inconsistency

## Fixes
- Add validation
- Use database transactions
- Enforce unique SKU
- Add error handling