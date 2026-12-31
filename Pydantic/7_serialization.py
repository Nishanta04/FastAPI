from pydantic import BaseModel, Field

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str = 'Male'
    age: int
    email: str
    address: Address

address_dict = {'city': 'New York',
                'state': 'NY',
                'pin': '10001'}
address1 = Address(**address_dict)  # Instance of Address model created using the dictionary

patient_dict = {'name': 'Nishanta',
                'age': 22, 
                'email': 'abc@gmail.com', 
                'address': address1}
patient1 = Patient(**patient_dict)  # Instance of Patient model created using the dictionary


# Serialization is the process of converting a data structure or object into a format that can be easily stored or transmitted, such as JSON or XML. In Pydantic, serialization is achieved using the model_dump() method, which converts a Pydantic model instance into a dictionary. The model_dump_json() method can be used to serialize the model instance into JSON format.
temp1 = patient1.model_dump(exclude={'address': {'pin'}})  # Exclude the 'pin' field from the nested Address model during serialization
temp2 = patient1.model_dump(include=['name', 'gender'])  # Include only the 'name' and 'gender' fields from the nested Address model during serialization
temp3 = patient1.model_dump_json() # Serialize the Patient model to JSON format
temp4 = patient1.model_dump_json(exclude_unset=True) # Serialize the Patient model to JSON format, excluding unset fields (In our case gender field is not set, so it will be excluded from the output)
print(temp1)
print(type(temp1))
print(temp2)
print(type(temp2))
print(temp3)
print(type(temp3))
print(temp4)
print(type(temp4))
