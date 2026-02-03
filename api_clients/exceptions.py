class NetworkError(Exception):
     def __init__(self,code=404,message="Resource Not Found"):
        self.code = code
        self.message = message

        super().__init__(code,message)

class UnauthorizedError(Exception):
    def __init__(self,code=401,message="Access Not Granted"):
        self.code = code
        self.message = message

        super().__init__(code,message)

class BadRequestError(Exception):
    def __init__(self,code=400,message="Bad Request"):
        self.code = code
        self.message = message

        super().__init__(code,message)


class ServerError(Exception):
    def __init__(self,code=500,message="Server Error"):
        self.code = code
        self.message = message

        super().__init__(code,message)

class ResourceNotFoundError(Exception):
    def __init__(self,code=404,message="Resource Not Found"):
        self.code = code
        self.message = message

        super().__init__(code,message)

class ApiClientError(Exception):
    def __init__(self,message = "Api Client Error"):
        self.message = message
        super().__init__(message)

