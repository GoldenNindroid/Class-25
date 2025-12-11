class dog:
    size = "small"

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

dog1 = dog("Rubbles", "Bulldog")
dog2 = dog("Noodle", "Poodle")

print("Dog1 is {} dog".format(dog1.size))
print("Dog2 is {} dog".format(dog2.size))


print("{} is a {}".format(dog1.name, dog1.breed))
print("{} is a {}".format(dog2.name, dog2.breed))