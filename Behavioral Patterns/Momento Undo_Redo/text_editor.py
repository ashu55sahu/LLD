from text_momento import TextMomento

class TextEditor:
    def __init__(self):
        self.__text = ''

    def write(self, new_text):
        self.__text += new_text

    def get_text(self):
        print(self.__text)

    def save(self):
        return TextMomento(self.__text)
    
    def restore(self, tm:TextMomento):
        self.__text = tm.get_saved_text()