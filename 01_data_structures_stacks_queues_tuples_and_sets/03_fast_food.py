from collections import deque
day_quantity_of_food = int(input())

orders_quantities = deque(map(int, input().split()))

max_order = max(orders_quantities)
print(max_order)

orders_complete = True

for order in range(len(orders_quantities)):
    current_order = orders_quantities[0]
    if not current_order <= day_quantity_of_food:
        orders_complete = False
        break
    else:
        day_quantity_of_food -= current_order
        orders_quantities.popleft()

if orders_complete:
    print("Orders complete")
else:
    print(f"Orders left:", *orders_quantities)




