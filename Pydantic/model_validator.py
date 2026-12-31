from pydantic import AnyUrl, BaseModel, EmailStr, Field, field_validator, model_validator
from typing import List,Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight: float
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

    # model_validator is used to do a type of custom validation that require multiple depending fields.
    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Emergency contact is required for patients above 60 years of age')
        return model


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