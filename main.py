
import asyncio
import time


# Задание 1. Создаём таймер
async def timer(name, sec):
    await asyncio.sleep(sec)
    print(f"{name} готово!")


# Задание 2. Запуск по очереди
async def sequential():
    print("\n--- Запуск по очереди ---")

    start = time.time()

    await timer("Таймер 1", 2)
    await timer("Таймер 2", 3)
    await timer("Таймер 3", 1)

    print("Время:", round(time.time() - start, 2), "секунд")


# Задание 3. Запуск через gather
async def parallel():
    print("\n--- Запуск через gather ---")

    start = time.time()

    await asyncio.gather(
        timer("Таймер 1", 2),
        timer("Таймер 2", 3),
        timer("Таймер 3", 1)
    )

    print("Время:", round(time.time() - start, 2), "секунд")


# Задание 4. Используем time.sleep
async def blocking_timer(name, sec):
    time.sleep(sec)
    print(f"{name} готово!")


async def blocking():
    print("\n--- Запуск с time.sleep ---")

    start = time.time()

    await asyncio.gather(
        blocking_timer("Таймер 1", 2),
        blocking_timer("Таймер 2", 3),
        blocking_timer("Таймер 3", 1)
    )

    print("Время:", round(time.time() - start, 2), "секунд")


# Задание 5. Кухня
async def cook(dish, sec):
    await asyncio.sleep(sec)
    print(f" {dish} готово!")


async def kitchen():
    print("\n--- Наша кухня ---")

    await asyncio.gather(
        cook("Пицца", 4),
        cook("Салат", 1),
        cook("Суп", 3),
        cook("Макароны", 2)
    )


# Главная функция
async def main():
    await sequential()
    await parallel()
    await blocking()
    await kitchen()


asyncio.run(main())




