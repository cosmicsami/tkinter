import calendar,tkinter
bg=tkinter.Tk()
bg.config(bg='cyan')
def getcalander():
    cyear=int(year.get())
    cal=calendar.calendar(cyear)
    cale=tkinter.Tk()
    cale.geometry('1000x1000')
    cale.title('calender')
    text=tkinter.Text(cale,width=100,height=100)
    text.pack()
    text.insert(tkinter.END,cal)
    cale.mainloop()
bg.geometry('1000x1000')
bg.title("calender")
note=tkinter.Label(bg,text='calender',bg='orange',font=('Comic Sans MS',100,'bold'))
note.pack()

yearntr=tkinter.Label(bg,text='enter year below',bg='orange',font=('Comic Sans MS',20,'bold'))
yearntr.pack()

year=tkinter.Entry(bg)
year.pack()

exit=tkinter.Button(bg,text="exit",bg='orange',font=('Comic Sans MS',20,'bold'))
exit.pack()

calander=tkinter.Button(bg,text="calander",bg='orange',font=('Comic Sans MS',20,'bold'),command=getcalander)

calander.pack()
bg.mainloop()


