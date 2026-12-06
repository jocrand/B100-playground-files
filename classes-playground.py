### define the Person class
# class Person:

#     #inside the class, define the initialization method (init function)
#     def __init__(self, input_name, input_age):
#         self.name = input_name
#         self.age = input_age

# ### create an object (instance of the class)
# person1 = Person("Jo", 42)

# print(person1)          #prints the memory address where the object is stored
# print(person1.name)
# print(person1.age)

### create another instance
# person2 = Person("Tanvir", 35)
# print(person2.age)

### assign an already existing object to another variable name
# new_person = person2

# print(new_person)
# print(person2)
# print(new_person is person2)

# print(new_person.name)

##### add a __str__ method to the Person class for print() purposes

# class Person:
#     pop = 0
    
#     def __init__(self, input_name, input_age):
#         Person.pop += 1
#         self.name = input_name
#         self.age = input_age

#     def __str__(self):
#         return self.name + " is " + str(self.age)       #we'll get a type error....

# person1 = Person("Jo", 42)
# print(person1.pop)

# person2 = Person("Tanvir", 35)
# print(person2.pop)
# print(person1.pop)

# person3 = Person("Alan", 15)
# print(person3)
# print(person2.pop)
      
####### add a class-side method
# class Person:
#     pop = 0

#     @classmethod
#     def update_pop(cls):
#         cls.pop += 1
    
#     def __init__(self, input_name, input_age):
#         self.name = input_name
#         self.age = input_age 
#         Person.update_pop()

#     def __str__(self):
#         return self.name + " is " + str(self.age)

# person1 = Person("Jo", 42)
# print(person1.pop)

# person2 = Person("Tanvir", 35)
# print(person2.pop)


########### add setters, getters
class Person:
    """ Class Person holds the attributes name and age"""

    pop = 0

    @classmethod
    def update_pop(cls):
        cls.pop += 1

    # INITIALIZATION
    def __init__(self, input_name, input_age):
        self.set_age(input_age)           # call the set_age() method
        self.set_name(input_name)         # call the set_name() method
        Person.update_pop()

    # SETTERS
    def set_age(self, recvd_age):
        if (isinstance(recvd_age, int) and recvd_age >0):
            self._age = recvd_age            # this is where the object's 'age' is actually assigned

    def set_name(self, recvd_name):
        if (isinstance(recvd_name, str)):
            self._name = recvd_name          # this is where the object's 'name' is actually assigned

    # GETTERS
    def get_age(self):
        return self._age

    def get_name(self):
        return self._name

    # PRINT FUNCTION
    def __str__(self):
        return self.name + " is " + str(self.age)      # we'll get an error.... need self._name, self._age

person1 = Person("Jo", 42)
print(person1.get_name())

# person2 = Person("Tanvir", 35)
# print(person2.get_age())



########## USE @property class decorator to control access and do setters
class Person:
    """ Class Person holds the attributes name and age"""

    pop = 0

    @classmethod
    def update_pop(cls):
        cls.pop += 1

    # INITIALIZATION
    def __init__(self, input_name, input_age):
        self.age = input_age               # refers to @property age ( = invokes the setter)
        self.name = input_name          # refers to @property name ( = invokes the setter)
        Person.update_pop()

    @property                      
    def age(self):
        return self._age
        
    @property                     
    def name(self):
        return self._name
    
    # SETTERS
    @age.setter                    # indicating the setter for the property 'age'
    def age(self, recvd_age):
        if (isinstance(recvd_age, int) and recvd_age > 0):
            self._age = recvd_age            # this is where the object's 'age' is actually assigned

    @name.setter
    def name(self, recvd_name):
        if (isinstance(recvd_name, str)):
            self._name = recvd_name          # this is where the object's 'name' is actually assigned

    # PRINT FUNCTION
    def __str__(self):
        return self.name + " is " + str(self.age)    # notice we don't need self._name since we are using @property 'name'

person1 = Person("Jo", 42)
# print(person1.name)
# print(person1.age)

# person2 = Person("Tanvir", 35)
# print(person2.name)
# print(person2.age)
# print(person2)
