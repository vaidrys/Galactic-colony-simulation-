import pygame
import random
import sys

# CONFIG
WIDTH, HEIGHT = 1200, 800
FPS = 30
WHITE = (240, 240, 240)
DARK = (10, 15, 25)
RED = (220, 60, 60)
GREEN = (80, 220, 100)
BLUE = (50, 100, 200)
YELLOW = (240, 220, 80)
GRAY = (50, 55, 70)
ORANGE = (255, 160, 60)
NEON_BLUE = (0, 255, 255)  

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nova Prime - Colonie Spatiale")
clock = pygame.time.Clock()
font = pygame.font.SysFont("couriernew", 18, bold=True)  # Font plus "tech"
font_big = pygame.font.SysFont("couriernew", 36, bold=True)

# CLASSES

class Resource:
    def __init__(self, name, qty=0, max_qty=9999):
        self.name = name
        self.qty = qty
        self.max_qty = max_qty

    def add(self, amt): self.qty = min(self.max_qty, self.qty + amt)
    def consume(self, amt): self.qty = max(0, self.qty - amt)

class Person:
    def __init__(self, name, role="Adulte", age_days=0):
        self.name = name
        self.role = role
        self.age_days = age_days
        self.health = 100
        self.morale = 100
        self.energy = 100
        self.alive = True

    def is_child(self):
        return self.age_days < 30

    def update(self):
        if not self.alive: return
        self.age_days += 1
        self.energy -= random.uniform(1.2, 3.5) if not self.is_child() else random.uniform(0.6, 1.8)
        self.morale -= random.uniform(0.3, 1.8)
        if random.random() < 0.012:
            self.health -= random.uniform(2, 9)
        if self.health <= 0 or self.energy <= 0 or self.morale <= 2:
            self.alive = False

    def rest(self):
        self.morale = min(100, self.morale + random.uniform(6, 14))
        self.energy = min(100, self.energy + random.uniform(12, 25))

    def feed(self):
        self.health = min(100, self.health + random.uniform(4, 10))
        self.energy = min(100, self.energy + random.uniform(5, 12))

class Building:
    def __init__(self, name, x, y, type_="Dôme"):
        self.name = name
        self.durability = 100.0
        self.x = x
        self.y = y
        self.type = type_

# COLONY

class Colony:
    def __init__(self):
        self.day = 0
        self.people = []
        self.resources = {
            "Nourriture": Resource("Nourriture", 1400, 8000),
            "Eau": Resource("Eau", 1000, 6000),
            "Énergie": Resource("Énergie", 800, 4000),
            "Matériaux": Resource("Matériaux", 600, 3000),
        }
        self.buildings = []
        self.log = ["Jour 0 - Atterrissage réussi"]
        self.game_over = False
        self.game_over_reason = ""
        self.starvation_days = 0
        self.blocked_days = 0

        self.add_building("Dôme central", 350, 220, "Dôme")

    def add_person(self, name=None, role="Adulte"):
        if name is None: name = f"P-{len(self.people)+1:02d}"
        self.people.append(Person(name, role))

    def add_building(self, name, x, y, type_="Dôme"):
        cost = 120 if type_ == "Dôme" else 80
        if self.resources["Matériaux"].qty >= cost:
            self.resources["Matériaux"].consume(cost)
            self.buildings.append(Building(name, x, y, type_))
            self.log_event(f"→ {name} ({type_}) construit")
        else:
            self.log_event("! Pas assez de matériaux")

    def max_population(self):
        return 10 + sum(10 for b in self.buildings if b.type == "Dôme")

    def current_population(self):
        return len([p for p in self.people if p.alive])

    def log_event(self, msg):
        self.log.append(f"J{self.day:>3} {msg}")
        if len(self.log) > 16: self.log.pop(0)

    def simulate_day(self):
        if self.game_over or self.blocked_days > 0:
            if self.blocked_days > 0: self.blocked_days -= 1
            return

        self.day += 1

        pop_alive = self.current_population()
        child_count = sum(1 for p in self.people if p.alive and p.is_child())

        food_need = pop_alive * 3 + child_count * 1.5
        water_need = pop_alive * 2 + child_count * 1
        energy_need = pop_alive * 2.5 + child_count * 0.8

        self.resources["Nourriture"].consume(int(food_need))
        self.resources["Eau"].consume(int(water_need))
        self.resources["Énergie"].consume(int(energy_need))

        if self.resources["Nourriture"].qty <= 0 or self.resources["Eau"].qty <= 0:
            self.starvation_days += 1
            if self.starvation_days >= 4:
                self.game_over = True
                self.game_over_reason = "Mort de faim/soif généralisée"
        else:
            self.starvation_days = 0

        if self.resources["Énergie"].qty <= 0:
            for p in self.people:
                if p.alive: p.energy -= 15
            self.log_event("→ Coupure d'énergie → fatigue générale")

        for p in self.people:
            if p.alive: p.update()

        for b in self.buildings:
            b.durability -= random.uniform(0.2, 1.2)
            b.durability = max(0, b.durability)

        self.trigger_event()

        if self.current_population() == 0:
            self.game_over = True
            self.game_over_reason = "Plus aucun survivant"

    def trigger_event(self):
        events = [
            ("Pluie de météorites", self._event_meteor_shower),
            ("Atterrissage de fusée", self._event_rocket_arrival),
            ("Découverte scientifique", self._event_scientific_discovery),
            ("Tempête de sable", self._event_sandstorm),
            ("Panne électrique majeure", self._event_major_power_failure),
            ("Naissance inattendue", self._event_spontaneous_birth),
            ("Festival communautaire", self._event_community_festival),
        ]
        name, action = random.choices(events, weights=[15, 12, 18, 14, 10, 8, 15], k=1)[0]
        action()
        self.log_event(f"Événement : {name}")

    def _event_meteor_shower(self):
        hits = random.randint(1, 4)
        damaged = 0
        for _ in range(hits):
            if self.buildings:
                b = random.choice(self.buildings)
                dmg = random.randint(15, 40)
                b.durability -= dmg
                damaged += 1
        self.log_event(f"→ {damaged} bâtiment(s) endommagé(s) par météorites")

    def _event_rocket_arrival(self):
        nb = random.randint(2, 5)
        for i in range(nb):
            self.add_person(f"Arrivant-{i+1}")
        self.resources["Matériaux"].add(random.randint(200, 500))
        self.resources["Nourriture"].add(random.randint(150, 350))
        self.log_event(f"→ Fusée atterrit ! +{nb} colons + ressources")

    def _event_scientific_discovery(self):
        bonus = random.choice(["moral", "energy", "food"])
        if bonus == "moral":
            for p in self.people:
                if p.alive: p.morale += random.uniform(8, 18)
            self.log_event("→ Découverte → moral général boosté")
        elif bonus == "energy":
            self.resources["Énergie"].add(400)
            self.log_event("→ Découverte → +400 énergie")
        else:
            self.resources["Nourriture"].add(300)
            self.log_event("→ Découverte → +300 nourriture")

    def _event_sandstorm(self):
        extra_cons = random.randint(80, 180)
        self.resources["Énergie"].consume(extra_cons)
        self.log_event(f"→ Tempête de sable → +{extra_cons} énergie consommée")

    def _event_major_power_failure(self):
        self.resources["Énergie"].qty = max(0, self.resources["Énergie"].qty // 3)
        self.log_event("→ Panne majeure → énergie ÷3")

    def _event_spontaneous_birth(self):
        if self.current_population() < self.max_population():
            self.add_person(role="Enfant")
            self.log_event("→ Naissance spontanée ! +1 enfant")

    def _event_community_festival(self):
        for p in self.people:
            if p.alive:
                p.morale += random.uniform(10, 22)
                p.energy += random.uniform(15, 30)
        self.log_event("→ Festival communautaire → moral & énergie restaurés")

    def reproduce(self):
        if self.current_population() >= self.max_population():
            self.log_event("! Population maximale atteinte")
            return
        if self.resources["Nourriture"].qty < 120:
            self.log_event("! Pas assez de nourriture pour reproduction")
            return
        self.resources["Nourriture"].consume(120)
        self.add_person(role="Enfant")
        for p in self.people:
            if p.alive: p.morale -= random.uniform(2, 8)
        self.log_event("→ Naissance ! +1 enfant (-nourriture, -moral)")

    def rocket_landing(self):
        if self.blocked_days > 0:
            self.log_event("! Attente de fin de cooldown")
            return
        self.add_person("Arrivant-1")
        self.add_person("Arrivant-2")
        self.add_person("Arrivant-3")
        self.add_person("Arrivant-4")
        self.resources["Matériaux"].add(400)
        self.resources["Nourriture"].add(300)
        self.blocked_days = 3
        self.log_event("→ Fusée atterrit ! +4 colons + ressources (3 jours bloqués)")

# FONCTIONS D'AFFICHAGE

def draw_bar(surf, x, y, w, h, val, maxv, color):
    pygame.draw.rect(surf, GRAY, (x, y, w, h), border_radius=4)
    fill = int(w * val / maxv) if maxv > 0 else 0
    pygame.draw.rect(surf, color, (x, y, fill, h), border_radius=4)

def draw_stars(screen, num_stars=200):
    for _ in range(num_stars):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        size = random.randint(1, 3)
        pygame.draw.circle(screen, WHITE, (x, y), size)

def draw_planet(screen):
    # Planète simple en bas
    pygame.draw.circle(screen, (200, 100, 50), (WIDTH // 2, HEIGHT + 50), 300)  # Sol orangé martien
    pygame.draw.circle(screen, (180, 80, 30), (WIDTH // 2 - 100, HEIGHT + 30), 150, width=20)  # Cratère

def draw_glow_button(screen, rect, color, text, glow_color=NEON_BLUE):
    pygame.draw.rect(screen, color, rect, border_radius=10)
    pygame.draw.rect(screen, glow_color, rect, width=2, border_radius=10)
    txt_surf = font.render(text, True, WHITE)
    screen.blit(txt_surf, (rect.x + rect.w // 2 - txt_surf.get_width() // 2, rect.y + rect.h // 2 - txt_surf.get_height() // 2))

def main():
    colony = Colony()
    roles = ["Ingénieur", "Agriculteur", "Scientifique", "Technicien"]
    for i in range(6):
        colony.add_person(role=random.choice(roles))

    paused = True

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not colony.game_over:
                mx, my = event.pos
                if 720 <= mx <= 1080:
                    if 540 <= my <= 580: colony.simulate_day()
                    elif 590 <= my <= 630:
                        for p in colony.people:
                            if p.alive: p.rest()
                        colony.log_event("Repos général → moral & énergie restaurés")
                    elif 640 <= my <= 680:
                        for p in colony.people:
                            if p.alive: p.feed()
                        colony.resources["Nourriture"].consume(80)
                        colony.resources["Eau"].consume(50)
                        colony.log_event("Distribution → santé & énergie + (-nourriture/eau)")
                    elif 690 <= my <= 730: colony.reproduce()
                    elif 740 <= my <= 780: colony.rocket_landing()

        if not paused and not colony.game_over and colony.blocked_days == 0:
            colony.simulate_day()

        # DESSIN
        screen.fill(DARK)
        draw_stars(screen)
        draw_planet(screen)

        # Titre
        title = font_big.render(f"NOVA PRIME - Jour {colony.day}", True, NEON_BLUE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 20))

        pop_text = font.render(f"Population : {colony.current_population()}/{colony.max_population()}", True, GREEN)
        screen.blit(pop_text, (800, 80))

        # Carte
        pygame.draw.rect(screen, (30, 40, 60), (120, 100, 580, 420), border_radius=15, width=2)
        for b in colony.buildings:
            col = GREEN if b.durability > 60 else YELLOW if b.durability > 25 else RED
            rect = pygame.Rect(b.x-25, b.y-25, 50, 50)
            pygame.draw.rect(screen, col, rect, border_radius=8)
            pygame.draw.rect(screen, NEON_BLUE, rect, width=1, border_radius=8)
            label = font.render(b.name[:10], True, WHITE)
            screen.blit(label, (b.x-20, b.y-10))

        # Stats ressources
        y = 120
        for name, res in colony.resources.items():
            color_bar = GREEN if res.qty > res.max_qty * 0.2 else RED
            draw_bar(screen, 760, y, 320, 26, res.qty, res.max_qty, color_bar)
            label = font.render(f"{name}: {int(res.qty)} / {res.max_qty}", True, WHITE)
            screen.blit(label, (760, y - 4))
            y += 36

        # Journal
        y_log = 540
        pygame.draw.rect(screen, (25, 35, 55), (140, y_log-35, 560, 240), border_radius=10)
        screen.blit(font.render("Journal Spatial :", True, BLUE), (150, y_log - 32))
        for line in colony.log[-10:]:
            screen.blit(font.render(line[:45], True, (220, 240, 255)), (150, y_log))
            y_log += 22

        # Boutons
        buttons = [
            ("Avancer 1 jour", 720, 540),
            ("Repos général", 720, 590),
            ("Nourrir & Hydrater", 720, 640),
            ("Reproduire (+enfant)", 720, 690),
            ("Atterrissage fusée", 720, 740),
        ]
        for text, bx, by in buttons:
            rect = pygame.Rect(bx, by, 360, 42)
            col = GRAY if colony.game_over or colony.blocked_days > 0 else (40, 70, 130)
            draw_glow_button(screen, rect, col, text)

        if colony.blocked_days > 0:
            blk = font.render(f"Blocage Orbital : {colony.blocked_days} jour(s) restant(s)", True, ORANGE)
            screen.blit(blk, (720, 500))

        if colony.game_over:
            ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            ov.fill((0,0,0,180))
            screen.blit(ov, (0,0))
            txt = font_big.render("GAME OVER", True, RED)
            screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - 80))
            reason = font.render(colony.game_over_reason, True, WHITE)
            screen.blit(reason, (WIDTH//2 - reason.get_width()//2, HEIGHT//2 + 10))
        elif paused:
            txt = font_big.render("PAUSE COSMIQUE", True, YELLOW)
            screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT - 60))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()