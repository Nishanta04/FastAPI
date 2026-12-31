from pydantic import AnyUrl, BaseModel, EmailStr, Field, field_validator
from typing import List,Dict, Optional, Annotated

# Field Validator is used to validate the fields of a Pydantic model. It allows you to define custom validation logic for specific fields in the model.

class Patient(BaseModel):
    name: str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight: float
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]


    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['gmail.com', 'yahoo.com', 'outlook.com']
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError(f'Not a valid domain, Email domain must be one of {valid_domains}')
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value): 
        return value.upper()


    @field_validator('age', mode='before')  # before means that the validation will be done before the value is assigned to the field (before type conversion), whereas after means that the validation will be done after the value is assigned to the field.
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age must be between 0 and 100')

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