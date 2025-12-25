import heapq

def min_connection_cost(cables):
    if not cables:
        return 0
    if len(cables) == 1:
        return 0

    # Перетворюємо список у купу (in-place)
    heapq.heapify(cables)
    
    total_cost = 0
    
    # Поки в купі більше одного кабелю
    while len(cables) > 1:
        # Дістаємо два найменші елементи
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        # Витрати на їх з'єднання
        current_cost = first + second
        total_cost += current_cost
        
        # Додаємо новий кабель назад у купу
        heapq.heappush(cables, current_cost)
        
    return total_cost

# Приклад використання:
cables = [4, 10, 3, 5, 1]
print(f"Мінімальні витрати: {min_connection_cost(cables)}")