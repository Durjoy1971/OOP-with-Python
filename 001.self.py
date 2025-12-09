class Cat:
    def __init__(self, name):
        self.name = name

    def meow(self):
        print(f"{self.name} says Meow!")
    
    def introduce(self):
        print(f"Hello, I am {self.name}, a lovely cat.")

cat1 = Cat("Whiskers")
cat2 = Cat("Mittens")

cat1.introduce()
cat2.meow()