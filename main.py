import json
import os

FILE_NAME = "orders.json"


def load_orders():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_orders(orders):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(orders, file, ensure_ascii=False, indent=4)


def add_order(orders):
    client = input("Имя клиента: ")
    product = input("Товар: ")
    price = float(input("Цена: "))

    order = {
        "client": client,
        "product": product,
        "price": price
    }

    orders.append(order)
    save_orders(orders)
    print("✅ Заказ добавлен")


def show_orders(orders):
    if not orders:
        print("Заказов нет")
        return

    for i, order in enumerate(orders, start=1):
        print(f"{i}. {order['client']} — {order['product']} — {order['price']} руб.")


def main():
    orders = load_orders()

    while True:
        print("\n1 — Добавить заказ")
        print("2 — Показать заказы")
        print("3 — Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            add_order(orders)
        elif choice == "2":
            show_orders(orders)
        elif choice == "3":
            print("Выход из программы")
            break
        else:
            print("❌ Неверный выбор")


if __name__ == "__main__":
    main()