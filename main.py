
import asyncio
import time


# 1. Асинхронный таймер
async def timer(name, sec):
    await asyncio.sleep(sec)
    print(f"{name} готово")


# 2. Последовательный запуск трёх таймеров
async def sequential():
    print("\n--- Задание 2: Последовательно ---")

    start = time.time()

    await timer("Таймер 1", 2)
    await timer("Таймер 2", 3)
    await timer("Таймер 3", 4)

    print(f"Общее время: {time.time() - start:.2f} секунд")


# 3. Параллельный (конкурентный) запуск через gather
async def parallel():
    print("\n--- Задание 3: asyncio.gather ---")

    start = time.time()

    await asyncio.gather(
        timer("Таймер 1", 2),
        timer("Таймер 2", 3),
        timer("Таймер 3", 4)
    )

    print(f"Общее время: {time.time() - start:.2f} секунд")


# 4. Использование time.sleep вместо asyncio.sleep
async def blocking_timer(name, sec):
    time.sleep(sec)
    print(f"{name} готово")


async def blocking():
    print("\n--- Задание 4: time.sleep ---")

    start = time.time()

    await asyncio.gather(
        blocking_timer("Таймер 1", 2),
        blocking_timer("Таймер 2", 3),
        blocking_timer("Таймер 3", 4)
    )

    print(f"Общее время: {time.time() - start:.2f} секунд")


# 5. Бонус: кухня
async def cook(name, sec):
    await asyncio.sleep(sec)
    print(f"{name} готово!")


async def kitchen():
    print("\n--- Задание 5: Кухня ---")

    start = time.time()

    await asyncio.gather(
        cook("Суп", 5),
        cook("Паста", 3),
        cook("Салат", 1),
        cook("Пицца", 4)
    )

    print(f"Время приготовления: {time.time() - start:.2f} секунд")


# Главная функция
async def main():
    await sequential()
    await parallel()
    await blocking()
    await kitchen()


# Запуск программы
if __name__ == "__main__":
    asyncio.run(main())