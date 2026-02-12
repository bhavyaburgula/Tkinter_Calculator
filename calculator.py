import tkinter as tk 
'''import Tkinter module
tk is an alias for Tkinter'''

# Button click handler
def press(v):
    entry.insert(tk.END,v)
'''called when a number or operator button is clicked
Inserts the pressed value at the end or entry widget'''

# clear function
def clear():
    entry.delete(0,tk.END)
'''clear the calculator screen
delets all characters from index 0 to END'''

# calculation function
def calc():
    try:
        result=eval(entry.get())
        '''entry.get() retrives the expression (e.g 5+3)
        eval() evaluates the string as a python expression'''
        entry.delete(0,tk.END)
        '''clears the old expression'''
        entry.insert(0,result)
        '''displays the result of expression'''
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Error")
        '''handles invalid expression (e.g 5++)
        displays "error" instead of creating'''

# main window function
root=tk.Tk()
'''creates the main application window'''
root.title("Calculator")
'''sets window title'''
root.configure(bg="#1e1e1e")
'''sets the background theme(dark theme)'''
root.resizable(False,False)

# entry widgets(display screen)
entry=tk.Entry(root,width=16,font=("Times new Roman",20),bg="#2d2d2d",fg="white",bd=0,justify="right")
entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
'''place entry at top
columnspan=4 makes it streach across 4 columns'''

# button labels
buttons=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]
'''represent calculator button stored in list to reduce repetitive code'''

# dynamic button creation
r=1
c=0
for b in buttons:     
    cmd=calc if b=="=" else lambda x=b:press(x)
    tk.Button(root,text=b,command=cmd,font=("Calibri",14),width=5,height=2,
              bg="#ff9500" if b in "+-*/" else "#3a3a3a",
              fg="white",bd=0).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    if c==4:
        r+=1
        c=0
# clear button
tk.Button(root,text="c",command=clear,font=("Calibri",14),bg="#ff9500",
          fg="white",bd=0,width=22,height=2).grid(row=r,column=0,columnspan=4,padx=4,pady=8)

# event loop
root.mainloop()