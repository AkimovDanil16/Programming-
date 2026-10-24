
class IngredientInventory:
    def __init__(self, max_slots=25, stack_limit=25):
        self.max_slots = max_slots
        self.stack_limit = stack_limit
        self.items = {}

    def add(self, name, amount=1):
        try:
            if amount <= 0:
                return False

            current = self.items.get(name, 0)

            if name not in self.items and len(self.items) >= self.max_slots:
                print("Інвентар інгредієнтів заповнений!")
                return False

            if current + amount > self.stack_limit:
                print("У слоті може бути максимум 25 інгредієнтів.")
                return False

            self.items[name] = current + amount
            return True

        except (TypeError, ValueError) as error:
            print(f"Помилка додавання: {error}")
            return False

    def remove(self, name, amount=1):
        try:
            if amount <= 0 or self.items.get(name, 0) < amount:
                return False

            self.items[name] -= amount

            if self.items[name] == 0:
                del self.items[name]

            return True

        except (TypeError, ValueError) as error:
            print(f"Помилка видалення: {error}")
            return False

    def show(self):
        print("\n--- Інгредієнти ---")

        if not self.items:
            print("Інвентар порожній.")
        else:
            for number, (name, amount) in enumerate(
                self.items.items(), start=1
            ):
                print(f"{number}. {name}: {amount}/25")

        print(f"Зайнято слотів: {len(self.items)}/{self.max_slots}")


class PotionInventory:
    def __init__(self, max_slots=10, stack_limit=10):
        self.max_slots = max_slots
        self.stack_limit = stack_limit
        self.items = {}

    def add(self, name, amount=1):
        try:
            if amount <= 0:
                return False

            current = self.items.get(name, 0)

            if name not in self.items and len(self.items) >= self.max_slots:
                print("Інвентар зіль заповнений!")
                return False

            if current + amount > self.stack_limit:
                print("У слоті може бути максимум 10 зіль.")
                return False

            self.items[name] = current + amount
            return True

        except (TypeError, ValueError) as error:
            print(f"Помилка додавання зілля: {error}")
            return False

    def remove(self, name, amount=1):
        try:
            if amount <= 0 or self.items.get(name, 0) < amount:
                return False

            self.items[name] -= amount

            if self.items[name] == 0:
                del self.items[name]

            return True

        except (TypeError, ValueError) as error:
            print(f"Помилка видалення зілля: {error}")
            return False

    def show(self):
        print("\n--- Готові зілля ---")

        if not self.items:
            print("Готових зіль поки немає.")
        else:
            for number, (name, amount) in enumerate(
                self.items.items(), start=1
            ):
                print(f"{number}. {name}: {amount}/10")

        print(f"Зайнято слотів: {len(self.items)}/{self.max_slots}")
