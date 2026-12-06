# DataValidator class

# Import modules
from pydantic import BaseModel, Field, ValidationError   
from loguru import logger

# Declare class
class DataValidator:

    class ProgramSchema(BaseModel):              # Define schema

        id : str                                 # Schema parameters
        Institution : str
        Program_name : str
        Detail_URL : str
        Degree : str
        Period_of_study : str
        Location : str
        study_mode : str
        deadlines : str

    # Define validate_data (Handles data validation)
    def validate_data(self , cleaned_data : list[dict]) -> list[dict]:

        validated_programs = []                         # Declare list

        for data in cleaned_data:                       # Validate each dictionary

            try:
                
                validated_program = self.ProgramSchema(**data)      # To learn (purpose of self)
                validated_dict = validated_program.model_dump()
                validated_programs.append(validated_dict)

            except ValidationError as error:                      # Handle exception

                logger.info(f"Error in program data : {error}")
                
        logger.success(f"Validator : Data validated successfully")
        return validated_programs                                 # return list[dict]
                
               


    