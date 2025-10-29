
class Inventaris:
    def __init__(self, food, attack_potion, health_potion, attack_potion_ammount, health_potion_ammount, food_ammount, mana_curse, mana_curse_ammount):
        self.food  = food
        self.attack_potion = attack_potion
        self.health_potion = health_potion
        self.food_ammount = food_ammount
        self.attack_potion_ammount = attack_potion_ammount
        self.health_potion_ammount = health_potion_ammount
        self.mana_curse = mana_curse
        self.mana_curse_ammount = mana_curse_ammount

class Spells:
    def __init__(self, fireball, lightning, curse):
        self.fireball = fireball
        self.lightning =lightning
        self.curse = curse

class Speler:
    def __init__(self, naam, HP, XP, mana):
        self.naam = naam
        self.HP = HP
        self.XP = XP
        self.mana = mana

class Attackdeck:
    def __init__(self):
        self

inventaris1 = Inventaris(
    food = 5, 
    attack_potion= 30, 
    health_potion= 25,
    mana_curse= 10,
    food_ammount= 3,
    health_potion_ammount=3,
    attack_potion_ammount=3,
    mana_curse_ammount= 3
)
#print(inventaris1.food) = 5

spells1 = Spells(
    fireball = 15,
    lightning = 10,
    curse = 7
)
#print(spells1.curse) = 7

speler1 = Speler(
    naam = "Wizzard",
    HP = 100,
    XP = 0,
    mana = 100
)
#print(speler1.naam) = Wizzard