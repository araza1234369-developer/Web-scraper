import requests               

class RequestEngine():        # Declare class (RequestEngine)

    def __init__(self , timeout : int = 10):     # Initialize the constructor (set timeout and session)
        self.__session = requests.Session()
        self.__timeout = timeout

    # function for sending http request to the server
    def make_request(self , url) -> requests.Response | str: 

        try:
           response = self.__session.get(url , timeout = self.__timeout)  # sending the request
           response.raise_for_status()                                  

           return response                                                # returning the response

        except requests.RequestException as error:                        # handling exceptions
          error_message = str(error)
          return error_message                                            # returning the error message


    def close(self):
       self.__session.close()                                             # closing the session 