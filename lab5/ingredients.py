
import random

BASE_INGREDIENTS = [
    "м'ята", "ромашка", "лаванда", "шавлія", "кропива",
    "женьшень", "мандрагора", "зоряний пил", "місячна роса",
    "сонячний цвіт", "драконяча луска", "феніксове перо",
    "кристал мани", "тіньовий гриб", "крижана ягода",
    "вогняний перець", "срібний мох", "золоте насіння",
    "ектоплазма", "камінь життя"
]

VARIANTS = [
    "звичайна", "срібна", "золота", "нічна", "ранкова",
    "гірська", "лісова", "крижана", "вогняна", "місячна"
]

# 20 назв × 10 варіантів = 200 інгредієнтів.
INGREDIENTS = [
    f"{variant} {name}"
    for name in BASE_INGREDIENTS
    for variant in VARIANTS
]


def give_daily_ingredients(inventory, amount=5):
    received = []

    for _ in range(amount):
        ingredient = random.choice(INGREDIENTS)

        if inventory.add(ingredient, 1):
            received.append(ingredient)

    return received
