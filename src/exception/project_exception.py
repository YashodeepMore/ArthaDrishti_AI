
import sys

class ProjectException(Exception):
    def __init__(self,error_message,error_details:sys):
        self.error_message = error_message
        _,_,exc_tb = error_details.exc_info()

        self.line_no = exc_tb.tb_lineno
        self.file_name = exc_tb.tb_frame.f_code.co_filename

    def __str__(self):
        return "Error occurred in python script name [ {0} ] line number [ {1} ] error message [ {2} ] \n".format(
            self.file_name,self.line_no,self.error_message)
    
if __name__ == "__main__":
    try:
        a= int(input())
        b = 4/a
        print("this will not print", b)
    except Exception as e:
        raise ProjectException(e,sys)