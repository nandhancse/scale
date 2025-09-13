from tkinter import*
def submit():
    print('The temperature is:',scale.get(),'degrees Celsius')#The get() helps to get the value from the scale

window = Tk()
window.title('Scale')
icon = PhotoImage(file='temperature_1779948.png')
window.iconphoto(True,icon)

hot = PhotoImage(file='8978717 (1).png')
label1=Label(image=hot,)
label1.pack()


scale = Scale(window,from_=0,to=100,length=500
              ,font=('Impact',20),
              bg='violet',fg='black',
              tickinterval=10,troughcolor='#69EAFF',width=50)
scale.set(50)#sets the scale value where we want
scale.pack()
cold = PhotoImage(file='10200616 (1).png')
label2=Label(image=cold,)
label2.pack()
button = Button(window,text= 'Submit',command=submit,font=('Ink Free',15),bg='red',fg='white',width=13)
button.pack()


window.mainloop()