import random

boss_hp = 100
roll_count = 0

while boss_hp > 0:
    input('Roll dice (press enter):')
    roll = random.randint(1, 24)
    crit = random.randint(0, 1)

    if roll >= 18 and crit == 1:
        roll = roll * 1.5
        print(f'You crit the boss for {roll} damage')
    elif crit == 0 and roll >= 18 or roll < 18:
        print(f'You hit the boss for {roll} damage')

    boss_hp -= roll
    if boss_hp <= 0:
        print()
    else:
        print(f'The boss has {boss_hp} hp remaining')
    roll_count += 1

print(f'You killed the boss in {roll_count} dice rolls')