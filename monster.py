import random

class Monster_stats:
    def __init__(self, naam, hp, mana):
        self.naam = naam
        self.hp = hp
        self.mana = mana
    @property
    def damage(self):
        return random.randint(1, 10)

monster_stat = Monster_stats(
    naam= "Dragon",
    hp = 250,
    mana = 100,

)
#print(monster_stat.naam) = Dragon
#print(monster_stat.damage) = random getal 1 tot 10
