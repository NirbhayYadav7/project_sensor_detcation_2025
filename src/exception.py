import sys #gives python runtime deatils to the object of the class

def error_message_detail(error, error_detail:sys):
    _,_,exc_tb = error_detail.exc_info() #gives tuple of 3 values, we need only 3rd value
    file_name = exc_tb.tb_frame.f_code.co_filename #gives file name where exception occured
    error_message = f"Error occured in python script name [{file_name}] line number [{exc_tb.tb_lineno}] error message [{str(error)}]"
    return error_message

class CustomException(Exception):
    def __init__(self, error_message, error_detail:sys): #where ever we call this custom exception this function runs automatically with 
                                                        #help this our upper function and store the value in self.error_message.
        super().__init__(error_message) #we are calling the constructor of parent class CustomException(built in class Exception)
        self.error_message = error_message_detail(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message #this will give printable string when we print the object of this class


