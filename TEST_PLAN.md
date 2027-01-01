# Test Plan - Inventory and Stock Control System

## Objective
Verify that products, stock movements, dashboard, reports and PDF export work correctly.

## Test Cases
| No | Test | Expected Result | Actual Result |
| --- | --- | --- | --- |
| 1 | Add category Snacks | Category saved | Pass |
| 2 | Add product Stasoft, stock 15 | Product saved, stock 15 | Pass |
| 3 | Stock in 10 units | Stock increases, movement recorded | Pass |
| 4 | Stock out more than available | Rejected, stock unchanged | Pass |
| 5 | Product stock below reorder level | Shows in low stock list | Pass |
| 6 | Open dashboard | Totals and recent movements shown | Pass |
| 7 | Open reports page | Stock totals and summary shown | Pass |
| 8 | Download PDF report | stock_report.pdf downloads | Pass |
| 9 | Login with wrong password | Login rejected | Pass |
| 10 | Automated unit tests | 8 tests pass, OK | Pass |

## Automated Tests
Run with: python manage.py test inventory
Result: Ran 8 tests, OK