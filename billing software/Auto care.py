from tkinter import *
from PIL import Image,ImageTk
from time import strftime
import os
import pytz
import tempfile
from tkinter import messagebox
from datetime import datetime
from tkinter import ttk
import time


################## Variables #########################
positive_width = 170
negative_width = 80 
font = "Times New Roman","30","bold"
font1 = "Times New Roman","15","bold"
font2 = "Times New Roman","15"

label_gap = 25
label_height = 30
x=40
formula = label_height+x
left_lebel_width = 150
left_entry_width = 200
initial_pos = 100
gap = 20

bills = r'F:\bills'
if not os.path.isdir(bills):
    os.makedirs(bills)

Product_list = ["Service","clutch Plate","A","B","C","d","g"]
total =[]
global tot
tot = False
my_list = []


ist = pytz.timezone('Asia/Kolkata')
software_version = 'v1.1'

######################## Global Variables #####################

global time_now
time_now = False
global date_now
date_now = False

############################  Functions  #####################

def clock():
    global time_now
    global date_now
    date_now = strftime("%d/%b/%Y")
    time_now = strftime("%I:%M:%S %p")
    date_label.config(text = date_now)
    #date_label.after(1000,clock)
    time_label.config(text = time_now)
    time_label.after(1000,clock)
    #print("date_now = ",date_now)

def add():
    global tot
    sea_entry=search_entry.get()
    p=price.get()
    print('price = ',p)
    qt=quantity.get()
    print('quantity = ',qt)
    tot = qt*p
    print("tot",tot)
    total.append(tot)
    print('total',total)
    ot = other.get()
    print('other = ',ot)
    search_entry.delete(0,END)
    other_entry.delete(0,END)
    #quantity_entry.delete(0,END)
    #price_entry.delete(0,END)

    quantity.set(0)
    price.set(0)
    
    Total = sum(total)
    print('total = ',Total)
    #text.insert(END,f"\n {sea_entry}\t\t\t  {p}\t       {qt}\t           {tot}")
    #text.insert(END,f"\n {ot}\t\t\t{p}\t\t{qt}\t\t{tot}")
    if sea_entry=="":

        if p<=0:
            messagebox.showerror("error","pls enter the price")
        
        
        elif qt<=0:
            messagebox.showerror("error","pls enter the quantity")
        else:
            text.insert(END,f"\n {ot}\t\t\t  {p}\t       {qt}\t           {tot}")
            totalamountshow_label.config(text=Total)
        #messagebox.showerror("error","pls enter the name")
    elif p<=0:
        messagebox.showerror("error","pls enter the price")

    elif qt<=0:
        messagebox.showerror("error","pls enter the quantity")
        
    else:
        #text.insert(END,"\n {sea_entry}\t\t\t{p}\t\t{qt}\t\t{tot}")
        text.insert(END,f"\n {sea_entry}\t\t\t  {p}\t       {qt}\t           {tot}")
        totalamountshow_label.config(text=Total)

def welcome():
    text.delete(1.0,END)
    text.insert(END,"\t\t\t\t\t\t\t\t       Shree Navnath Auto Care And AutoParts")
    text.insert(END,"\n ")
    text.insert(END,f"\n Customer Name :{customername.get().capitalize()}")
    text.insert(END,f"\n Contact No. :{mobile.get()}")
    text.insert(END,f"\n Bike No :{bike_no.get().upper()}")
    text.insert(END,"\n ")
    text.insert(END,"\n===============================================")
    text.insert(END,f"\n Product Name\t\t\tPrice\t      Quantity\t      Total")
def continuesadd(e):
    pass
def update(data):
    listbox.delete(0,END)
    for i in data:
        listbox.insert(END,i)
def search(e):
    search_entry.delete(0,END)
    search_entry.insert(0,listbox.get(ACTIVE))
    
def check(event):
    typed = search_entry.get()
    if typed == "":
        data = Product_list
    else:
        data = []
        for i in Product_list:
            if typed.lower() in i.lower():
                data.append(i)
    update(data)

def generate_bill():
    if customername.get() =='':
        messagebox.showerror("error","pls enter the name of customer")
    elif bike_no.get() == '':
        messagebox.showerror("error","pls enter the Bike No")
    else:
        print("bill function ",total)
        #total_quantity = text.get(8.0,(8.0+float(len(total))))
        total_quantity = text.get(9.0,(9.0+float(len(total))))
        welcome()
        text.insert(END,"\n")
        text.insert(END,total_quantity,"\n")
        Total = sum(total)
        text.insert(END,"\n")    
        text.insert(END,"\n ===============================================")
        text.insert(END,f"\n Total \t\t\t\t\t             {Total}")
        text.insert(END,"\n ===============================================")

def savebill():
    op=messagebox.askyesno("save bill","do you want to save this bill")
    if op>0:

        text.insert(2.0,f"\t{date_now}")
        text.insert(2.0,f"{ time_now}")
        bill_data = text.get(1.0,END)
        f1 = open(r"F:\bills/"+str(customername.get().capitalize()+str(bike_no.get().upper()))+".txt","w")
        f1.write(bill_data)
    
        #op=messagebox.showinfo("save",f"bill no.{name.get()}saved succesfully")
        f1.close()

def bill():
    '''p=price.get()
    qt=quantity.get()
    tot = qt*p
    print("tot",tot)
    for i in range(0,len(total)):
        addition = addition+total[i]
        print(addition)'''
    print("bill function ",total)

    total_quantity = text.get(8.0,(8.0+float(len(total))))
    
    welcome()
    text.insert(END,"\n")
    text.insert(END,total_quantity,"\n")
    
    Total = sum(total)
    text.insert(END,"\n")    
    text.insert(END,"\n ============================")
    text.insert(END,f"\n Total \t\t\t\t\t\t\t{Total}")
    text.insert(END,"\n =============================")

def printbill():
    data = text.get(1.0,"end-1c")
    filename = tempfile.mktemp(".txt")
    open(filename,"w").write(data)
    os.startfile(filename,"print")

win=Tk()
width = win.winfo_screenwidth()
height = win.winfo_screenheight()
#win.geometry(f"{width}x{height}")
#win.geometry("{width}x{height}".format(width=width,height=height))
win.title("Navnath Auto Care")
win.geometry("%ix%i+0+0"%(width,height-negative_width))
#win.config(bg="purple")

customername = StringVar()
mobile = IntVar()
bike_no = StringVar()
price = IntVar()
other = StringVar()
quantity = IntVar()
################## Images ###########################

window_img = Image.open('windows.png')
windows_img = ImageTk.PhotoImage(window_img)

start = Image.open('shreenavnath.jpg').resize((100,100))
start_img = ImageTk.PhotoImage(start)

detail_img = Image.open('detail.png')
details_img = ImageTk.PhotoImage(detail_img)

data_img = Image.open('white.png')
datas_img = ImageTk.PhotoImage(data_img)

main_frame = Label(win,image=windows_img)
main_frame.place(x=0,y=0,width=width,height=height)




################# title area ###############################

##ef0b83
#6300d9

title_frame = Frame(win,bg="#03005B")
title_frame.place(x=0,y=0,width=width,height=100,)

label1 = Label(title_frame,image=start_img)
label1.place(x=0,y=0)

title_label = Label(title_frame,text="Shree Navnath Auto Care And AutoParts",bg="#03005B",fg="#FCB305",font=font,bd=3)
title_label.place(x=width/4,y=20)

owner_label = Label(title_frame,text="Your Name",bg="#03005B",fg="yellow",font = font2)
owner_label.place(x=width/2+374,y=65)


##########################left side###############################################

#detail_frame = Frame(win,bg = "#6300d9")
detail_frame = Frame(win,bg = "#250193")

detail_frame.place(x=0,y=100,width = width,height=height-negative_width)
#detail_label=Label(detail_frame,image=details_img)
#detail_label.place(x=0,y=100,width = width/2-positive_width,height=height-negative_width)



#frame = Frame(detail_frame,width=200,height=2,bg="white")
#frame.place(x=50,y=100)



#detail_label=Label(detail_frame,text="Customers Detail",font=font1)
#detail_label.place(x=50,y=20,width=300,height=label_height)

customer_label = Label(detail_frame,text="Customer Name",fg="white",bg="#250193",font=font1)
customer_label.place(x=10,y=10,width=left_lebel_width,height=label_height)
customer_entry = Entry(detail_frame,text="Customer Name",font=font2,textvariable=customername)
customer_entry.place(x=170,y=10,width=left_entry_width,height=label_height)

mobile_label = Label(detail_frame,text="Contact No.",fg="white",bg="#250193",font=font1)
mobile_label.place(x=430,y=10,width=left_lebel_width,height=label_height)
mobile_entry = Entry(detail_frame,font=font2,textvariable=mobile)
mobile_entry.place(x=620,y=10,width=left_entry_width,height=label_height)

billno_label = Label(detail_frame,text="Bill No.",font=font1,fg="white",bg="#250193")
billno_label.place(x=830,y=10,width=left_lebel_width,height=label_height)

date_entry = Entry(detail_frame,text="Customer Name",font=font2)
date_entry.place(x=980,y=10,width=left_entry_width,height=label_height)

bike_label = Label(detail_frame,text="Bike No.",fg="white",bg="#250193",font=font1)
bike_label.place(x=10,y=50,width=left_lebel_width,height=label_height)
bike_entry = Entry(detail_frame,font=font2,textvariable=bike_no)
bike_entry.place(x=170,y=50,width=left_entry_width,height=label_height)

date_label = Label(detail_frame,text="Date",font=font1,fg="white",bg="#250193")
date_label.place(x=430,y=50,width=left_lebel_width,height=label_height)

time_label = Label(detail_frame,text="time",font=font1,fg="white",bg="#250193")
time_label.place(x=620,y=50,width=left_lebel_width,height=label_height)

#date_entry = Entry(detail_frame,text="Customer Name",font=font2)
#date_entry.place(x=620,y=50,width=left_entry_width,height=label_height)

search_button = Button(detail_frame,text="Search",font=font2,bd=3)
search_button.place(x=1200,y=10,width=100,height=label_height)



items_label = Label(detail_frame,text="Items",font=font1,fg="white",bg="#250193",anchor="w")
items_label.place(x=10,y=100,width=150,height=label_height)

quantity_label = Label(detail_frame,text="Quantity",font=font1,fg="white",bg="#250193",anchor="w")
quantity_label.place(x=450,y=100,width=150,height=label_height)
quantity_entry = Entry(detail_frame,textvariable=quantity,font=font2)
quantity_entry.place(x=620,y=100,width=200,height=label_height)

totalamount_label = Label(detail_frame,text="Total Amount",font=font1,fg="white",bg="#250193",anchor="w")
totalamount_label.place(x=10,y=350,width=left_lebel_width,height=label_height)

totalamountshow_label = Label(detail_frame,text="",font=font1,fg="black",bg="white",anchor="w")
totalamountshow_label.place(x=170,y=350,width=200,height=label_height)

othercharges_label = Label(detail_frame,text="Other",font=font1,fg="white",bg="#250193",anchor="w")
othercharges_label.place(x=10,y=170,width=150,height=label_height)
other_entry = Entry(detail_frame,textvariable=other,font=font1)
other_entry.place(x=170,y=170,width=200,height=label_height)

price_label = Label(detail_frame,text="Price",font=font1,fg="white",bg="#250193",anchor="w")
price_label.place(x=450,y=170,width=150,height=label_height)
price_entry = Entry(detail_frame,textvariable=price,font=font1)
price_entry.place(x=620,y=170,width=200,height=label_height)

'''label = Label(detail_frame,text="Back Bearings",font=font1,fg="white",bg="#250193",anchor="w")
label.place(x=20,y=initial_pos*3.5,width=150,height=label_height)

label = Label(detail_frame,text="Chain Wheel",font=font1,fg="white",bg="#250193",anchor="w")
label.place(x=20,y=initial_pos*4,width=150,height=label_height)

label = Label(detail_frame,text="Wash",font=font1,fg="white",bg="#250193",anchor="w")
label.place(x=20,y=initial_pos*4.5,width=150,height=label_height)'''

############## Entry #################





'''brake_entry = Entry(detail_frame,text="Brake Liner",font=font1)
brake_entry.place(x=190,y=initial_pos*2,width=70,height=label_height)

oil_entry = Entry(detail_frame,text="Oil",font=font1)
oil_entry.place(x=190,y=initial_pos*2.5,width=70,height=label_height)

rear_entry = Entry(detail_frame,text="Rear Bearings",font=font1)
rear_entry.place(x=190,y=initial_pos*3,width=70,height=label_height)

back_entry = Entry(detail_frame,text="Back Bearings",font=font1)
back_entry.place(x=190,y=initial_pos*3.5,width=70,height=label_height)

wheel_entry = Entry(detail_frame,text="Chain Wheel",font=font1)
wheel_entry.place(x=190,y=initial_pos*4,width=70,height=label_height)'''

#bill_entry = Entry(detail_frame,text="Bill",font=font1)
#bill_entry.place(x=250,y=initial_pos*4.5,width=70,height=label_height)

#label=Label(win,text="search")
#label.place(x=20,y=20,width=50,height=30)

product_frame = Frame(detail_frame)
product_frame.place(x=170,y=130,width=left_entry_width,height=20)

search_entry=Entry(detail_frame)
search_entry.place(x=170,y=100,width=left_entry_width,height=30)


scrolllist=Scrollbar(product_frame,orient=VERTICAL)
scrolllist.pack(side=RIGHT,fill=Y)
listbox=Listbox(product_frame,yscrollcommand=scrolllist.set)
scrolllist.config(command=listbox.yview)
listbox.pack(fill=BOTH,expand=1)
listbox.bind("<<ListboxSelect>>",search)
search_entry.bind("<KeyRelease>",check)

new_button = Button(detail_frame,text="New Bill",font=font2,bd=3)
new_button.place(x=100, y=450,width=100,height=label_height)

add_button = Button(detail_frame,text="Add Items",font=font2,bd=3,command=add)
add_button.place(x=250, y=450,width=100,height=label_height)

bill_button = Button(detail_frame,text="Generate Bill",command=generate_bill,font=font2,bd=3)
bill_button.place(x=400, y=450,width=110,height=label_height)

save_button = Button(detail_frame,text="Save Bill",command=savebill,font=font2,bd=3)
save_button.place(x=550, y=450,width=100,height=label_height)

print_button = Button(detail_frame,text="Print",font=font2,bd=3,command = printbill)
print_button.place(x=150, y=520,width=100,height=label_height)

back_button = Button(detail_frame,text="Back",font=font2,bd=3)
back_button.place(x=300, y=520,width=100,height=label_height)

Exit_button = Button(detail_frame,text="Exit",font=font2,bd=3)
Exit_button.place(x=450, y=520,width=100,height=label_height)
############### right side ################################################

data_frame = Frame(win,bg = "white")
data_frame.place(x=width/2+140,y=150,width = width/2-140,height=height-negative_width)
scroll = Scrollbar(data_frame,orient=VERTICAL)
scroll.pack(side=RIGHT,fill=BOTH)
text = Text(data_frame,font=font2,yscrollcommand=scroll.set)
scroll.config(command = text.yview)
text.pack(fill=BOTH,expand=1)

#data_label=Label(data_frame,image=datas_img)
#data_label.place(x=width/2-50,y=100,width = width/2+50,height=height-negative_width)
clock()
welcome()
update(Product_list)

win.mainloop()


