from tkinter import *
window=Tk()
window.geometry('400x400')
window.title('Password strength checker app')
def stength_checker():
    lbl1=Label(window,text='type a password for a scan',bg='#483D8B',fg='#000080')
    
    if lbl1>=5:
        lbl2=Label(window,text='Weak Password',bg='#FF0000',fg='#FF0000')
    elif lbl1==6-8:
        lbl3=Label(window,text='Medium Password',bg='#FFFF00',fg='#FFFF00')
    elif lbl1==8-12:
        lbl4=Label(window,text='Strong Password',bg='#90EE90',fg='#90EE90')
    elif lbl1<12:
        lbl5=Label(window,text='Very Strong Password',bg='#006400',fg='#006400')
    btn=Button(window,text='Enter Password for a scan',bg='#000000',fg='#ffffff',command=stength_checker)
    lbl1.pack()
    lbl2.pack()
    lbl3.pack()
    lbl4.pack()
    lbl5.pack()
    btn.pack()
window.mainloop()