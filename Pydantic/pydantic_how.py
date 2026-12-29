from pydantic import AnyUrl, BaseModel, EmailStr, Field
from typing import List,Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(min_length=1, max_length=50, title="Name of the patient", description="Full name of the patient")]

    email: Annotated[EmailStr, Field(title="Email of the patient")] # EmailStr is a Pydantic type that validates email addresses

    linkedin_url: Annotated[AnyUrl, Field(title="LinkedIn URL of the patient")] # AnyUrl is a Pydantic type that validates URLs

    age: Annotated[int, Field(ge=0, title="Age of the patient")] # Field is used to add validation and metadata to the model field

    weight: Annotated[float, Field(gt=0, strict=True)] # strict=True means that the value must be of type float

    married: Annotated[Optional[bool], Field(default=None, title="Married", description="Indicates if the patient is married")]

    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]

    contact_details: Annotated[Dict[str, str], Field(default={}, title="Contact Details")]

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