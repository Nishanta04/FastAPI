from pydantic import AnyUrl, BaseModel, EmailStr
from typing import List,Dict, Optional

class Patient(BaseModel):
    name: str
    email: EmailStr          # EmailStr is a Pydantic type that validates email addresses
    linkedin_url: AnyUrl     # AnyUrl is a Pydantic type that validates URLs
    age: int
    weight: float
    married: Optional[bool] = False          # Optional is used to indicate that the field is not required and can be None
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted into database')

patient_info = {'name': 'Nishanta',
                'email': 'abc@gmail.com',
                'linkedin_url': 'https://www.linkedin.com/in/nishanta',
                'age': 22,
                'weight': 76.5, 
                'contact_details': {'phone': '123-456-7890'}}  # Dictionary containing patient information
patient1 = Patient(**patient_info)  # Instance of Patient model created using the dictionary

insert_patient_data(patient1)