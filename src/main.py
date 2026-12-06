from utils.request_engine import RequestEngine
from utils.response_handler import ResponseHandler
from utils.parser import Parser
from utils.cleaner import DataCleaner
from utils.exporter import DataExporter
from utils.data_validator import DataValidator
import requests
from loguru import logger

def main():


    url = "https://www.daad.de/en/studying-in-germany/universities/all-degree-programmes/"

    request_engine = RequestEngine()
    response_handler = ResponseHandler()
    parser = Parser(url)
    cleaner = DataCleaner()
    validator = DataValidator()
    exporter = DataExporter()

    try:
        response = request_engine.make_request(url)

        if isinstance(response , str):
            logger.info(f"Error making request: {response}")
            return

        logger.success(f"Request Engine : Request successfull...")
        logger.success(f"Request status : {response.status_code}")

    finally:
        request_engine.close()


    validated_response = response_handler.response_validator(response)

    if not isinstance(validated_response , requests.Response):
        logger.info(f"Error : {validated_response}")
        return

    logger.success(f"Response Handler : Html structure successfully recieved.")
  

    parsed_data = parser.parse(validated_response.text)

    cleaned_data = cleaner.clean_data(parsed_data)

    validated_data = validator.validate_data(cleaned_data)

    exporter.export_to_xlsx(validated_data)

if __name__ == "__main__":

    main()