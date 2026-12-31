def insert_patient_data(name: str, age: int):
    if type(name) == str and type(age) == int:
        if age < 0:
            raise ValueError("Age cannot be negative")
        else:
            print(name)
            print(age)
            print('inserted into database')
    else:
        raise TypeError("Incorrect data type")


insert_patient_data("Nishanta", 22)  # Valid input