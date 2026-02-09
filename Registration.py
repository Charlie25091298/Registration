import tkinter
import tkinter.ttk

screen = tkinter.Tk()
screen.geometry("600x600")
screen.title("Student Registration")

title = tkinter.Label(screen,text="Student Registration")
selectionLabel = tkinter.Label(screen,text="Select course:")
courses = ["Game Development","AI Development","IT","Python Basics"]
selectionCombobox = tkinter.ttk.Combobox(screen)
selectionCombobox["values"] = courses
timeSelectLabel = tkinter.Label(screen,text="Select time:")
timingselect = tkinter.IntVar()
radioButton1 = tkinter.ttk.Radiobutton(screen,text="Morning",variable=timingselect,value=0)
radioButton2 = tkinter.ttk.Radiobutton(screen,text="Evening",variable=timingselect,value=1)
enrollmentLabel = tkinter.Label(screen,font=("ariel",14,"bold"),fg="green")
def enroll() :
    timing = timingselect.get()
    if timing == 0 :
        timing = "Morning"
    if timing == 1 :
        timing = "Evening"    
    course = selectionCombobox.get()
    enrollmentString = f"You have successfully enrolled in {course}\n during the {timing}!"
    enrollmentLabel.config(text= enrollmentString)
enrollButton = tkinter.Button(screen,text="Enroll Now",bg="orange",command=enroll)



title.place(x=300,y=10)
selectionLabel.place(x=300,y=100)
selectionCombobox.place(x=300,y=130)
timeSelectLabel.place(x=300,y=200)
radioButton1.place(x=250,y=230)
radioButton2.place(x=350,y=230)
enrollButton.place(x=325,y=260)
enrollmentLabel.place(x=100,y=330)
screen.mainloop()
