import random
import data_module as data

def random_room():
    return random.choice(data.rooms)

def random_event():
    return random.choice(data.events)

def random_item(room):
    return random.choice(data.items[room])

def random_damage():
    return random.randint(5, 20)

def shuffle_rooms():
    rooms = data.rooms[:]
    random.shuffle(rooms)
    return rooms

def sample_events():
    return random.sample(data.events, 2)