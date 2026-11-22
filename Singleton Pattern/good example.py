class Logger:
    #class variable
    _obj = None
    def __new__(cls):
        if cls._obj is None:
            cls._obj = super().__new__(cls)
        return cls._obj


log1=Logger()
log2=Logger()
print(id(log1))
print(id(log2))
print(log1 is log2) 
print(id(log1) == id(log2)) 