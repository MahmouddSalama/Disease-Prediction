from msilib.schema import TextStyle
import tkinter as tk
from tkinter import *
from tkinter import ttk
from turtle import position, width
from help import predict

def task( val_1,val_2,val_3,val_4,val_5,val_6,val_7,val_8,val_9,val_10,val_11,val_12,val_13,val_14,val_15):

    res=predict(0,val_1,val_2,val_3,val_4,val_5,val_6,val_7,val_8,val_9,val_10,val_11,val_12,val_13,val_14,val_15)
    # res =predict( modelnum,-0.34152523,  0.021149  , -0.25590001,  0.25027019, -0.80515759,
    #                 -0.17136663,  0.04111726, -0.40772154, -0.47676885, -0.20665866,
    #                 0.05966972,  0.02022635,  0.00809671,  0.03236941,  0.25972537)
    tk.Label(root, text="The prediction value for disease is {}".format(res)).place(x=220, y=300)

# setting root window:
root = tk.Tk()
root.title("Disease Prediction")
root.geometry("600x350")
###############################################################################
# options = ["Logistic Regression", "DecisionTreeClassifier", "SVM"]
# models={

#     "Logistic Regression":0,
#     "DecisionTreeClassifier":1,
#     "SVM":2,
# }

##############################################################################################################################################################################3
tk.Label(root, text="val_1").place(x=50, y=35)
val_1=Entry(root)
val_1.place(x=150,y=35)
###################################
tk.Label(root, text="val_2").place(x=50, y=60)
val_2=Entry(root)
val_2.place(x=150,y=60)
#####################################
tk.Label(root, text="val_3").place(x=50, y=85)
val_3=Entry(root)
val_3.place(x=150,y=85)
#####################################
###################################
tk.Label(root, text="val_4").place(x=50, y=110)
val_4=Entry(root)
val_4.place(x=150,y=110)
###################################
tk.Label(root, text="val_5").place(x=50, y=135)
val_5=Entry(root)
val_5.place(x=150,y=135)
#####################################
tk.Label(root, text="val_6").place(x=50, y=160)
val_6=Entry(root)
val_6.place(x=150,y=160)
###################################
tk.Label(root, text="val_7").place(x=50, y=185)
val_7=Entry(root)
val_7.place(x=150,y=185)
#####################################
tk.Label(root, text="val_8").place(x=50, y=210)
val_8=Entry(root)
val_8.place(x=150,y=210)
#####################################
tk.Label(root, text="val_9").place(x=300, y=35)
val_9=Entry(root)
val_9.place(x=420,y=35)
#####################################
tk.Label(root, text="val_10").place(x=300, y=60)
val_10=Entry(root)
val_10.place(x=420,y=60)
# ##########################################
tk.Label(root, text="val_11").place(x=300, y=85)
val_11=Entry(root)
val_11.place(x=420,y=85)
#####################################
tk.Label(root, text="val_12").place(x=300, y=110)
val_12=Entry(root)
val_12.place(x=420,y=110)
#####################################
tk.Label(root, text="val_13").place(x=300, y=135)
val_13=Entry(root)
val_13.place(x=420,y=135)
# ##########################################
tk.Label(root, text="val_14").place(x=300, y=160)
val_14=Entry(root)
val_14.place(x=420,y=160)
# ##########################################
tk.Label(root, text="val_15").place(x=300, y=185)
val_15=Entry(root)
val_15.place(x=420,y=185)


# selected_option = tk.StringVar()

# # set the initial value of the StringVar
# selected_option.set(options[0])

# # create the OptionMenu widget
# option_menu = tk.OptionMenu(root, selected_option, *options,)
# option_menu.place(x=150,y=150)
# option_menu.pack()
# print(selected_option)

####################################


b=Button(root,text="predict",width=15,command=lambda:task(
float(val_1.get()),
float(val_2.get()),
float(val_3.get()),
float(val_4.get()),
float(val_5.get()),
float(val_6.get()),
float(val_7.get()),
float(val_8.get()),
float(val_9.get()),
float(val_10.get()),
float(val_11.get()),
float(val_12.get()),
float(val_13.get()),
float(val_14.get()),
float(val_15.get()),
))

b.pack()
b.place(x=250,y=250)

############################################
# window in mainloop:

root.mainloop()
