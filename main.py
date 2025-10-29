import player
import monster
import random

def UI():
    print(f"{player.speler1.naam}:")
    print(f"HP= {player.speler1.HP}")
    print(f"XP= {player.speler1.XP}")
    print(f"Mana= {player.speler1.mana}")
    print("")
    print(f"{monster.monster_stat.naam} deed {monster.monster_stat.damage} damage!")
    print(f"{monster.monster_stat.naam}:")
    print(f"HP= {monster.monster_stat.hp}")
    print(f"Damage= {monster.monster_stat.damage}")
    print(f"Mana= {monster.monster_stat.mana}")
    print("=================================")
    return
def game():

    while player.speler1.HP >= 0 or monster.monster_stat.hp >= 0:
        #attack speler side
        UI()
        print("Selcteer aanval: Fireball, Lightning, Curse")
        print("Selecteer potion: food, healing, attack, mana curse")
        vraag = input("aanval: ").lower()
        print("")            
        if vraag == "fireball":
            monster.monster_stat.hp -= player.spells1.fireball
            player.speler1.mana -= 20
            print(f"Fireball!! Monster nam {player.spells1.fireball} damage!")
        
        if vraag == "lightning":
            monster.monster_stat.hp -= player.spells1.lightning
            player.speler1.mana -= 10
            print(f"Lightning!! Monster nam {player.spells1.lightning} damage!")
        
        if vraag == "curse":
            monster.monster_stat.hp -= player.spells1.curse
            player.speler1.mana -= 7
            print(f"Curse!! Monster nam {player.spells1.curse} damage!")

        if vraag == "fireball lightning":
            combo_damage = (player.spells1.fireball + player.spells1.lightning)
            monster.monster_stat.hp -= combo_damage
            player.speler1.mana -= 30
            print(f"Combo! {monster.monster_stat.naam} nam {(player.spells1.fireball + player.spells1.lightning)} damage!")

        #idee:  combineer spells om krachtigere damage doen✓, spells nemen af van de mana✓, mana verlaagd spell damageX
        #       monster mana heeft effect op monster damageX, je kan een potion voor monster mana vermindering casten✓
        #       jouw mana kan verhoogd worden door Food✓, voor de fight moet je een deck bouwen max 4 itemsX
        #       je kan blijven spelen en na elke monster krijg je xp✓, xp verhood spell damageX, je kan geen infinite 
        #       potions hebben✓, na elke monster krijg je random (inventaris) lootX, random monster met random statsX
        #       als alles gedaan is: zet om naar een 2d game, bouw eigen game engine, spitemap, etc...
        ########################################################################
        #mana speler side
        player.speler1.mana += 15 #elke ronde +15
        if player.speler1.mana >= 100:
            player.speler1.mana = 100
            print("maximum mana")
        if vraag == "mana":
            if player.inventaris1.food_ammount > 0:
                player.inventaris1.food_ammount -= 1    
                player.speler1.mana += player.inventaris1.food -15
            else:
                print("food is op")
        ########################################################################
        #potion speler side
        if vraag == "healing":
            if player.inventaris1.health_potion_ammount > 0:
                player.inventaris1.health_potion_ammount -= 1
                player.speler1.HP += player.inventaris1.health_potion
                player.speler1.mana -= 15
                print(f"{player.speler1.naam} healed {player.inventaris1.health_potion} HP met health potion!")
            else:
                print("health potions zijn op")
        
        if vraag == "attack":
            if player.inventaris1.attack_potion_ammount > 0:
                player.inventaris1.attack_potion_ammount -= 1
                monster.monster_stat.hp -= player.inventaris1.attack_potion
                player.speler1.mana -= 15
                print(f"{player.speler1.naam} gooide attack potion en deed {player.inventaris1.attack_potion} damage")
            else:
                print("attack potions zijn op")
        
        if vraag == "mana curse":
            if player.inventaris1.mana_curse_ammount > 0:
                player.inventaris1.mana_curse_ammount -= 1
                monster.monster_stat.mana -= player.inventaris1.mana_curse
                player.speler1.mana -= 15
                print(f"{player.speler1.naam} casten mana curse op {monster.monster_stat.naam} en deed {player.inventaris1.mana_curse} damage")
            else:
                print("mana curse is op")    
        ########################################################################
        #monster side
        damage= monster.monster_stat.damage
        player.speler1.HP -= damage
        monster.monster_stat.mana -= damage
        monster_rand = random.randint(1,10)
        if monster_rand == 5:
            monster.monster_stat.mana += 30
            print(f"{monster.monster_stat.naam} kreeg 30 mana!")                  
        ########################################################################        
        #win side
        if monster.monster_stat.hp <= 0:
            print(f"{player.speler1.naam} won: {monster.monster_stat.naam} is dood!")
            player.speler1.XP += 100
            UI()
            break
        if player.speler1.HP <= 0:
            print(f"{monster.monster_stat.naam} won: {player.speler1.naam} is dood!")
            UI()
            break
        if player.speler1.mana <= 0:
            print(f"{monster.monster_stat.naam} won: {player.speler1.naam} is uitgeput!")
            UI()
            break
        if monster.monster_stat.mana <= 0:
            print(f"{player.speler1.naam} won: {monster.monster_stat.naam} is uitgeput!")
            player.speler1.XP += 100
            UI()
            break

game()
print("wil je opnieuw spelen (y/n)")
while input() == "y":
    player.speler1.HP = 100
    player.speler1.mana = 100
    monster.monster_stat.hp = 250
    monster.monster_stat.mana = 100
    game()
else:
    print("bedankt om te spelen")
    print("=================================")   