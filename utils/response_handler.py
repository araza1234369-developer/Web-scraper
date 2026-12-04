import requests
from loguru import logger            

class ResponseHandler():

    def response_validator(self , response : requests.Response) -> requests.Response | str:

        if not isinstance(response , requests.Response):
            return logger.info(f"Invalid response object recieved.")

        html_content = response.text.lstrip().lower()

        if html_content.startswith("<!doctype html>") or html_content.startswith("<html>"):
            return response

        return logger.info(f"Invalid html structure recieved.")