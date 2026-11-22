from text_momento import TextMomento

class History:
    def __init__(self):
        self.__history = []
        self.poped_lst = []

    def save_state(self, tm:TextMomento):
        self.__history.append(tm)

    def get_history(self):
        for i in range(len(self.__history)):
            print(f"{i}: {self.__history[i].get_saved_text()}")
    def undo(self):
        if self.__history:
            poped = self.__history.pop()
            self.poped_lst.append(poped)
            return self.__history[-1] if len(self.__history)> 0 else TextMomento("")
        return None

    def redo(self):
        if self.poped_lst:
            self.__history.append(self.poped_lst[-1])
            self.poped_lst.pop()
            return self.__history[-1]
        return None