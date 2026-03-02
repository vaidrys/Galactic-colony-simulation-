# galactic_colony_simulation2

import random
import math
import json
import time

class Entity:
    def __init__(self, name):
        self.name = name
        self.id = random.randint(100000, 999999)
    def to_dict(self):
        return {'name': self.name, 'id': self.id}

class Resource:
    def __init__(self, name, quantity=0):
        self.name = name
        self.quantity = quantity
    def add(self, amount):
        self.quantity += amount
    def consume(self, amount):
        self.quantity = max(0, self.quantity - amount)

class Colonist(Entity):
    def __init__(self, name, role):
        super().__init__(name)
        self.role = role
        self.health = 100
        self.morale = 100
    def work(self):
        self.morale -= random.randint(0, 2)
    def rest(self):
        self.morale = min(100, self.morale + 5)

class Building(Entity):
    def __init__(self, name, durability=100):
        super().__init__(name)
        self.durability = durability
    def decay(self):
        self.durability -= random.uniform(0.1, 1.0)

class Colony:
    def __init__(self, name):
        self.name = name
        self.colonists = []
        self.resources = {}
        self.buildings = []
        self.day = 0

    def add_colonist(self, colonist):
        self.colonists.append(colonist)

    def add_resource(self, resource):
        self.resources[resource.name] = resource

    def add_building(self, building):
        self.buildings.append(building)

    def simulate_day(self):
        self.day += 1
        for c in self.colonists:
            c.work()
        for b in self.buildings:
            b.decay()
        for r in self.resources.values():
            r.consume(random.randint(0, 3))

    def summary(self):
        print(f"Day {self.day} Summary for {self.name}")
        print(f"Colonists: {len(self.colonists)}")
        for r in self.resources.values():
            print(f"Resource {r.name}: {r.quantity}")

class RandomEventSystem1:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem2:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem3:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem4:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem5:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem6:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem7:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem8:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem9:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem10:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem11:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem12:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem13:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem14:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem15:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem16:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem17:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem18:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem19:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem20:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem21:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem22:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem23:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem24:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem25:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem26:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem27:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem28:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem29:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem30:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem31:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem32:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem33:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem34:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem35:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem36:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem37:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem38:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem39:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem40:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem41:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem42:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem43:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem44:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem45:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem46:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem47:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem48:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem49:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem50:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem51:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem52:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem53:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem54:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem55:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem56:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem57:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem58:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem59:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem60:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem61:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem62:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem63:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem64:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem65:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem66:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem67:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem68:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem69:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem70:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem71:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem72:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem73:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem74:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem75:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem76:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem77:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem78:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem79:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem80:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem81:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem82:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem83:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem84:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem85:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem86:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem87:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem88:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem89:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem90:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem91:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem92:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem93:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem94:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem95:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem96:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem97:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem98:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem99:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

class RandomEventSystem100:
    def __init__(self):
        self.event_log = []

    def trigger(self, colony):
        event_type = random.choice(['meteor', 'solar_flare', 'disease', 'festival'])
        if event_type == 'meteor':
            for b in colony.buildings:
                b.durability -= random.randint(1, 10)
        elif event_type == 'solar_flare':
            for c in colony.colonists:
                c.morale -= random.randint(1, 5)
        elif event_type == 'disease':
            for c in colony.colonists:
                c.health -= random.randint(1, 10)
        elif event_type == 'festival':
            for c in colony.colonists:
                c.morale += random.randint(5, 15)
        self.event_log.append(event_type)

def analytics_module_1(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_2(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_3(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_4(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_5(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_6(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_7(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_8(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_9(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_10(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_11(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_12(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_13(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_14(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_15(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_16(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_17(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_18(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_19(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_20(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_21(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_22(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_23(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_24(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_25(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_26(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_27(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_28(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_29(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_30(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_31(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_32(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_33(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_34(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_35(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_36(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_37(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_38(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_39(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_40(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_41(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_42(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_43(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_44(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_45(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_46(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_47(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_48(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_49(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_50(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_51(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_52(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_53(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_54(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_55(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_56(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_57(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_58(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_59(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_60(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_61(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_62(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_63(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_64(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_65(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_66(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_67(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_68(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_69(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_70(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_71(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_72(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_73(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_74(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_75(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_76(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_77(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_78(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_79(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_80(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_81(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_82(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_83(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_84(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_85(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_86(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_87(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_88(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_89(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_90(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_91(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_92(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_93(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_94(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_95(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_96(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_97(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_98(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_99(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def analytics_module_100(colony):
    avg_health = sum([c.health for c in colony.colonists]) / max(1, len(colony.colonists))
    avg_morale = sum([c.morale for c in colony.colonists]) / max(1, len(colony.colonists))
    total_resources = sum([r.quantity for r in colony.resources.values()])
    return {'health': avg_health, 'morale': avg_morale, 'resources': total_resources}

def main():
    colony = Colony('Nova Prime')
    for i in range(20):
        colony.add_colonist(Colonist(f'Colonist_{i}', random.choice(['Engineer','Scientist','Farmer'])))
    colony.add_resource(Resource('Food', 500))
    colony.add_resource(Resource('Water', 500))
    colony.add_resource(Resource('Energy', 500))
    for i in range(10):
        colony.add_building(Building(f'Habitat_{i}'))
    event_system = RandomEventSystem1()
    for _ in range(100):
        colony.simulate_day()
        event_system.trigger(colony)
    colony.summary()

if __name__ == '__main__':
    main()