from tkinter import *
from tkinter.ttk import Combobox
root = Tk()
cb = Combobox(root)
cb['values'] = ("Select 1", "Option 2", "Option 3")  
cb.current(0) ##[its depends on you ]   
cb.pack(padx=10, pady=10)  
root.mainloop()
