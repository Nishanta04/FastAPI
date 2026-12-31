from pydantic import BaseModel, Field

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    email: str
    address: Address  # Nested model is used to define a model within another model. It allows you to define a model that is nested within another model. This is useful when you want to define a model that has a complex structure, such as a model that has a list of other models or a model that has a dictionary of other models.


# Better organization of related data (e.g., vitals, address, insurance)
# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)
# Readability: Easier for developers and API consumers to understand
# Validation: Nested models are validated automatically-no extra work needed

address_dict = {'city': 'New York',
                'state': 'NY',
                'pin': '10001'}
address1 = Address(**address_dict)  # Instance of Address model created using the dictionary

patient_dict = {'name': 'Nishanta',
                'gender': 'Male',
                'age': 22, 
                'email': 'abc@gmail.com', 
                'address': address1}
patient1 = Patient(**patient_dict)  # Instance of Patient model created using the dictionary


print(patient1.name)
print(patient1.gender)
print(patient1.age)
print(patient1.email)
print(patient1.address.city)
print(patient1.address.state)
print(patient1.address.pin)