import time
for hour in range(0,24): # Первое значение часов - 0
    for min in range(0,60): # Первое значение мин - 0
        for sec in range(0,60):
            print(f"{hour}:{min}:{sec}")
            time.sleep(1) # Задержка в 1 секунду