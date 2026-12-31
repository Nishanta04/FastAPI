from pydantic import AnyUrl, BaseModel, EmailStr, Field, field_validator, model_validator, computed_field
from typing import List,Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    linkedin_url: AnyUrl
    age: int 
    weight: float # in kgs
    height: float # in meters
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]


    # computed_field is used to define a property that is computed based on other fields in the model. It allows you to define a property that is not stored in the database but can be computed based on other fields in the model.
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height**2), 2)



def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.height)
    print(patient.bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted into database')

patient_info = {'name': 'Nishanta',
                'email': 'abc@gmail.com',
                'linkedin_url': 'https://www.linkedin.com/in/nishanta',
                'age': 22,
                'weight': 77.5, 
                'height': 1.75,
                'contact_details': {'phone': '123-456-7890'}}  # Dictionary containing patient information
patient1 = Patient(**patient_info)  # Instance of Patient model created using the dictionary

insert_patient_data(patient1)