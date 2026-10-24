
from ingredients import give_daily_ingredients
from inventory import IngredientInventory, PotionInventory
from potions import POTION_NAMES, POTION_PRICES
from shop import sell_potions

MAX_DAYS = 10
GOAL_GOLD = 500


class Player:
    def __init__(self):
        self.name = "Алхімік"
        self.gold = 0
        self.day = 1
        self.ingredients = IngredientInventory()
        self.potions = PotionInventory()


def brew_potion(player):
    try:
        print("\n--- Книга зіль ---")

        for number, name in enumerate(POTION_NAMES, start=1):
            print(f"{number}. {name}")

        print("0. Повернутися в меню")
        choice = int(input("Виберіть зілля: "))

        if choice == 0:
            return

        if choice < 1 or choice > len(POTION_NAMES):
            print("Неправильний номер зілля.")
            return

        potion = POTION_NAMES[choice - 1]

        # Для варіння потрібно вибрати два наявні інгредієнти.
        ingredients = list(player.ingredients.items.items())

        if sum(amount for _, amount in ingredients) < 2:
            print("Потрібно щонайменше два інгредієнти.")
            return

        print("\nВаші інгредієнти:")

        for number, (name, amount) in enumerate(ingredients, start=1):
            print(f"{number}. {name}: {amount} шт.")

        try:
            first_choice = int(input("Номер першого інгредієнта: "))
            second_choice = int(input("Номер другого інгредієнта: "))

            if not (1 <= first_choice <= len(ingredients)):
                print("Неправильний номер першого інгредієнта.")
                return

            if not (1 <= second_choice <= len(ingredients)):
                print("Неправильний номер другого інгредієнта.")
                return

            first_name = ingredients[first_choice - 1][0]
            second_name = ingredients[second_choice - 1][0]

            # Якщо вибрано той самий інгредієнт двічі,
            # його кількість має бути не меншою за дві одиниці.
            if first_name == second_name:
                if player.ingredients.items[first_name] < 2:
                    print("Для цього потрібно дві одиниці інгредієнта.")
                    return

            # Перевіряємо, чи є місце для готового зілля.
            current = player.potions.items.get(potion, 0)

            if potion not in player.potions.items:
                if len(player.potions.items) >= player.potions.max_slots:
                    print("Інвентар зіль заповнений!")
                    return

            if current >= player.potions.stack_limit:
                print("У цьому слоті вже максимально зіль.")
                return

            # Забираємо два інгредієнти.
            player.ingredients.remove(first_name, 1)
            player.ingredients.remove(second_name, 1)

            if player.potions.add(potion, 1):
                print(f"Успішно створено: {potion}")
            else:
                print("Не вдалося додати зілля до інвентаря.")

        except ValueError:
            print("Введіть номер цифрами.")

    except ValueError:
        print("Помилка: введіть номер зілля цифрами.")
    except Exception as error:
        print(f"Помилка під час варіння: {error}")


def show_status(player):
    print("\n" + "=" * 40)
    print(f"День: {player.day}/{MAX_DAYS}")
    print(f"Золото: {player.gold}/{GOAL_GOLD}")
    print("=" * 40)


def start_day(player):
    print(f"\n===== ДЕНЬ {player.day} =====")

    received = give_daily_ingredients(player.ingredients, 5)

    if received:
        print(f"Ви отримали інгредієнтів: {len(received)}")
        for ingredient in received:
            print(f"- {ingredient}")
    else:
        print("Не вдалося отримати інгредієнти. Перевірте інвентар.")


def end_day(player):
    print("\nКінець дня. Час продати зілля.")
    sell_potions(player)

    if player.gold >= GOAL_GOLD:
        print("\nВИ ПЕРЕМОГЛИ!")
        print("Ви зібрали 500 золота та відкрили алхімічну крамницю.")
        return True

    if player.day >= MAX_DAYS:
        print("\nВИ ПРОГРАЛИ!")
        print("Десять днів минуло, але потрібної суми зібрати не вдалося.")
        print(f"Ваш результат: {player.gold}/{GOAL_GOLD} золота.")
        return True

    player.day += 1
    return False


def start_game():
    player = Player()

    print("=" * 40)
    print("       RPG: ПРИГОДИ АЛХІМІКА")
    print("=" * 40)
    print(f"Мета: заробити {GOAL_GOLD} золота за {MAX_DAYS} днів.")
    print("Щодня отримуйте інгредієнти, варіть зілля та продавайте їх.")

    finished = False

    while not finished:
        start_day(player)
        day_finished = False

        while not day_finished:
            show_status(player)

            print("\n1. Переглянути інгредієнти")
            print("2. Переглянути зілля")
            print("3. Зварити зілля")
            print("4. Продати зілля та завершити день")
            print("5. Вийти з гри")

            try:
                choice = int(input("Оберіть дію: "))

                if choice == 1:
                    player.ingredients.show()

                elif choice == 2:
                    player.potions.show()

                elif choice == 3:
                    brew_potion(player)

                elif choice == 4:
                    finished = end_day(player)
                    day_finished = True

                elif choice == 5:
                    print("Ви вийшли з гри.")
                    return

                else:
                    print("Оберіть пункт від 1 до 5.")

            except ValueError:
                print("Помилка: введіть номер пункту цифрами.")
            except Exception as error:
                print(f"Помилка меню: {error}")
