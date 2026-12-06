from datetime import datetime   # for checking dd.mm.yyyy format in birthday

class Person:

    def __init__(self, name, bday, pport):
        self.set_name(name)
        self.set_bday(bday)
        self.set_pport(pport)

    def __str__(self):
        return f"Name {self.name}, Birthday {self.bday}"    

    def set_name(self, n):
        """Sets the name if contains 3 to 20 characters.
        Otherwise raises a custom InvalidNameException."""
        if isinstance(n, str) and len(n) > 2 and len(n) < 21:
            self.name = n
        else:
            raise InvalidNameException(n)

    def set_bday(self, b):
        """Sets the bday if format dd.mm.yyyy
        otherwise raises custom InvalidBirthdayException."""

        # This is a way of checking digits and .'s located correctly,
        # but it will allow invalid dates like 00.00.0000 and 99.99.9999 :
        # for digit_index in [0, 1, 3, 4, 6, 7, 8, 9]:
        #     if not b[digit_index].isdigit():
        #         raise InvalidBirthdayException(b)
        #     for dot_index in [2, 5]:
        #         if b[dot_index] != ".":
        #             raise InvalidBirthdayException(b)
        # self.bday = b
        
        # Using the datetime package will automatically check valid dates:
        try:
            b_date = datetime.strptime(b, "%d.%m.%Y") 
        except:
            raise InvalidBirthdayException(b)
        self.bday = b 

    def set_pport(self, p):
        """Sets passport if value contains 9 alphanumeric characters
        and first character is a letter,
        otherwise raises custom InvalidPassportException."""
        if len(p) == 9:
            if not p[0].isalpha():
                raise InvalidPassportException(p)
            else:
                for index in range(1,9):
                    if not p[index].isalnum():
                        raise InvalidPassportException(p)
        else:
            raise InvalidPassportException(p)
        pass

class InvalidNameException(Exception):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Name '{self.name}' does not contain between 3 and 20 characters."

class InvalidBirthdayException(Exception):
    def __init__(self, bday):
        self.bday = bday

    def __str__(self):
        return f"Birthday '{self.bday}' is not in valid dd.mm.yyyy format."

class InvalidPassportException(Exception):
    def __init__(self, pport):
        self.pport = pport

    def __str__(self):
        return f"Passport number '{self.pport}' is not valid: must have length==9 and begin with letter."

################################################################################################
def main():

    # p = Person("Jo", "2026.5.1", "45HHH3125")
    try:
        p = Person("Johannah", "2.12.1999", "i5HHH3125")
    except InvalidNameException:
        print("Sorry, the person could not be instantiated due to an invalid name.")
    except InvalidBirthdayException:
        print("Sorry, the person could not be instantiated due to an invalid birthday.")
    else:
        print("Person successfully instantiated")
        print(p)
    # finally:
    #     print('hi')
    # x = 5
    # print(x)


if __name__ == "__main__":
    main()




def test_exceptions():
# Test #1: Valid birthday
    print("Valid birthday")
    try:
        p = Person("Jose", "03.04.1997", "45HHH3125")
    except InvalidBirthdayException:
        print("Sorry, the person could not be instantiated due to an invalid birthday.")
    else:
        print("Valid Birthday given")

    # Test #2: Invalid birthday - Char not Int
    new_birthday = "03.H4.1997"
    print(f"Invalid birthday: {new_birthday}")
    try:
        p = Person("Jose", new_birthday, "45HHH3125")
    except InvalidBirthdayException:
        print("Sorry, the person could not be instantiated due to an invalid birthday.")
    else:
        print("Valid Birthday given")

    # Test #3: Valid?!? birthday - Bad date passed
    new_birthday = "35.04.1997"
    print(f"Valid (but incorrect style) birthday: {new_birthday}")
    try:
        p = Person("Jose", new_birthday, "45HHH3125")
    except InvalidBirthdayException:
        print("Sorry, the person could not be instantiated due to an invalid birthday.")
    else:
        print("Valid Birthday given")