
from potions import POTION_PRICES


def sell_potions(player):
    try:
        if not player.potions.items:
            print("Немає зіль для продажу.")
            return

        potions = list(player.potions.items.items())

        print("\n--- Продаж зіль ---")

        for number, (name, amount) in enumerate(potions, start=1):
            print(
                f"{number}. {name} — {amount} шт. "
                f"({POTION_PRICES[name]} золота за одне)"
            )

        print("0. Продати всі зілля")
        choice = int(input("Ваш вибір: "))

        if choice == 0:
            earned = 0

            for name, amount in list(player.potions.items.items()):
                earned += POTION_PRICES[name] * amount
                player.potions.remove(name, amount)

            player.gold += earned
            print(f"Усі зілля продано. Зароблено {earned} золота.")

        elif 1 <= choice <= len(potions):
            name, amount = potions[choice - 1]
            quantity = int(input(f"Скільки продати (1–{amount})? "))

            if quantity < 1 or quantity > amount:
                print("Некоректна кількість.")
                return

            earned = POTION_PRICES[name] * quantity
            player.potions.remove(name, quantity)
            player.gold += earned

            print(f"Продаж завершено. Отримано {earned} золота.")

        else:
            print("Такого пункту немає.")

    except ValueError:
        print("Помилка: потрібно ввести число.")
    except KeyError as error:
        print(f"Не вдалося знайти ціну зілля: {error}")
    except Exception as error:
        print(f"Помилка продажу: {error}")
