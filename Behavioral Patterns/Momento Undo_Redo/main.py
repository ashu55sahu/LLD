from text_momento import TextMomento
from text_editor import TextEditor
from history import History


te = TextEditor()
history = History()
te.write("hello")
history.save_state(te.save())
te.write(" world")
history.save_state(te.save())
te.write(" good")
history.save_state(te.save())
te.write(" bye")
history.save_state(te.save())
te.get_text()
te.restore(history.undo())
te.get_text()
te.restore(history.undo())
te.get_text()
te.restore(history.undo())
te.get_text()
te.restore(history.redo())
te.get_text()
te.restore(history.redo())
te.get_text()
te.restore(history.redo())
te.get_text()
