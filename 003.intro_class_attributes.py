# While instance attributes are unique to each object, class attributes are shared by every instance of the class – like a team jersey that everyone on the team wears. Think of class attributes as "global" data for the entire class.

class Dog:
    # Class attributes
    species = "Canis lupus familiaris"
    legs = 4
    total_created = 0
    famous_dogs = ["Lassie", "Snoopy", "Scooby-Doo"]

    # Instance attributes
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        # Increment the total_created class attribute each time a new Dog is created
        Dog.total_created += 1

# Create some dogs
dog1 = Dog("Max", "Golden Retriever")
dog2 = Dog("Luna", "Husky")
dog3 = Dog("Charlie", "Poodle")

# Accessing class attributes - via the class
print(Dog.total_created)    # → 3
print(Dog.species)          # → Canis lupus familiaris

# Accessing class attributes - via instances - not common but possible
print(dog1.legs)            # → 4 (accessed via instance too!)
print(dog2.famous_dogs)     # → ['Lassie', 'Snoopy', 'Scooby-Doo']