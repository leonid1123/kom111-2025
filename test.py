#текстовая игра
'''
Битва с гоблинами
гоблин:
HP=3
урон = 0..3
Рыцарь
HP=100
урон = 2..4

'''
import random
knight_hp = 100
goblin_hp = 3
goblin_is_alive = True
goblins_killed = 0
knight_is_alive = True

while knight_is_alive:
    if not(goblin_is_alive) :
        goblin_hp = 3
        goblin_is_alive = True
        print("гоблин бежит на рыцаря!!!")
    while goblin_is_alive:
        print("гоблин тыкает палкой")
        dmg = random.randint(0,3)
        knight_hp -= dmg #knight_hp = knight_hp - dmg
        if knight_hp <= 0:
            print("Рыцарь погиб !")
            print(f"Рыцарь зарубил: {goblins_killed} гоблинов")
            knight_is_alive = False
            break
        print(f"гоблин тыкнул на: {dmg} урона, осталось: {knight_hp} здоровья")
        print("Рыцарь рубит гоблина")
        input("нажми Enter чтобы ударить гоблина")
        knight_dmg = random.randint(2,4)
        goblin_hp -= knight_dmg
        if goblin_hp <= 0:
            goblin_is_alive = False
            goblins_killed += 1
            print("Рыцарь зарубил гоблина")
        else:
            goblin_is_alive = True
            print(f"Гоблин еще жив, осталось {goblin_hp} жизней")