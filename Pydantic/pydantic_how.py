from pydantic import BaseModel
from typing import List,Dict, Optional

class Patient(BaseModel):
    name: str
    age: int
    weight: float = None
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str] = None

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted into database')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('updated in database')

patient_info = {'name': 'Nishanta', 'age': 22, 'weight': 76.5, 'contact_details': {'email': 'abc@example.com', 'phone': '123-456-7890'}}  # Dictionary containing patient information
patient1 = Patient(**patient_info)  # Instance of Patient model created using the dictionary

update_patient_data(patient1)

insert_patient_data(patient1)