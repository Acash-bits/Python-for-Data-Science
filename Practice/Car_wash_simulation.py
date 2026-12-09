from collections import deque

# Simulatig a car wash

# Cars in queue
cars = ['Honda', 'Tesla', 'Toyota', 'Audi' , 'BMW' , 'Mini Cooper',
              'Hilux', 'Alto', 'Wagonr', 'Swift']

cars_waiting = ['Lexus', 'Rolls Royce', 'Innova', 'Thar', 'Jeep']

# Creating queue by converting cars list into dequeue object
queue = deque(cars)

for car in cars_waiting:
    print(queue.popleft(), "is Done! Collect it from reception")
    queue.append(car)
    print(f"{car} is added to queue")