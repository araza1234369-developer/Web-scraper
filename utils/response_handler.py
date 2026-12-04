# Response handler class

import requests               # Import modules (request and loguru)
from loguru import logger            

class ResponseHandler():      # Declare class

    # Define response handler function (handles the response object)
    def response_validator(self , response : requests.Response) -> requests.Response | str:

        # Check response object -> return error log (if invalid)
        if not isinstance(response , requests.Response):             
            return logger.info(f"Invalid response object recieved.") 

        html_content = response.text.lstrip().lower()                  

        # Verify response object -> return success log (if valid)
        if html_content.startswith("<!doctype html>") or html_content.startswith("<html>"):
            return response

        return logger.info(f"Invalid html structure recieved.")