import string
from random import choices

ENTIRE=tuple(string.ascii_letters + string.digits)
SYMBOLS=tuple(string.punctuation)
class Generator():

    def __init__(self,length):
        self.length=length
        self.list=ENTIRE
        self.password=""
        self.many=[]

    def symbol(self):
        self.list+=SYMBOLS
    
    def calculate(self):
        self.password="".join(choices(self.list,k=self.length))
        self.list=ENTIRE
    
    def multiple(self):
        for i in range(5):
            self.many.append("".join(choices(self.list,k=self.length)))
        self.list=ENTIRE
