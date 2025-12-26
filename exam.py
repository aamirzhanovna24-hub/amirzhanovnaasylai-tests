class Fighter:
    def_init_(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.alive = True

    def attack_enemy(self, enemy):
        damage = self.attack - enemy.defense
        if damage < 1:
            damage = 1

        print(f"{self.name} attacks {enemy.name}")
        enemy.take_damage(damage)

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.alive = False
            print(f"{self.name} has died")
        else:
            print(f"{self.name} takes {damage} damage. Health: {self.health}")

    def is_alive(self):
        return self.alive

    def show_stats(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Attack: {self.attack}")
        print(f"Defense: {self.defense}")
        print(f"Alive: {self.alive}")

class BattleArena:
    def_init_(self):
        self.fighters = ()

    def add_fighter(self, fighter):
        self.fighters.append(fighter)

    def get_alive_fighters(self):
        return (fighter for fighter in self.fighters if fighter.is_alive())

    def start_battle(self):
        print("Battle started")

        round_number = 1
        while len(self.get_alive_fighters()) > 1:
            print(f"Round {round_number} ")

            alive_fighters = self.get_alive_fighters()
            fighter1, fighter2 = random.sample(alive_fighters, 2)

            fighter1.attack_enemy(fighter2)

            if fighter2.is_alive():
                fighter2.attack_enemy(fighter1)

            print("Current fighter stats:")
            for fighter in self.fighters:
                fighter.show_stats()

            round_number += 1

    def show_winner(self):
        alive_fighters = self.get_alive_fighters()
        if alive_fighters:
            winner = alive_fighters(0)
            print(f"Winner: {winner.name}")
        else:
            print("No winner. All fighters have fallen.")

if_name_ = "main"

    knight = Fighter("Knight", 50, 15, 5)
    orc = Fighter("Orc", 45, 18, 6)
    mage = Fighter("Mage", 40, 20, 3)
    
arena = BattleArena()

   
arena.add_fighter(Knight)
arena.add_fighter(Orc)
arena.add_fighter(Mage)

arena.start_battle()

arena.show_winner()


