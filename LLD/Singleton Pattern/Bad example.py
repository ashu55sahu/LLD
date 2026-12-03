class Logger:
    def __init__(self,file_name:str):
        self.file_name=file_name
        self.log_count=0

    def Log(self,text:str):
        print(f'Logged file :{self.file_name}:{text}')
        self.log_count+=1

#DB log
log1 = Logger("app.log")
#Staff log
log2 = Logger("app.log")
#config Log
log3 = Logger("app.log")

log1.Log("DB connected")
log2.Log("Staff X logged in")
log3.Log("Config file loaded")
print(log1.log_count)
print(log2.log_count)
print(log3.log_count)

