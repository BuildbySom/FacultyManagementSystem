import pandas as pd
import numpy as np

pd.set_option('display.max_columns',20)

#path='D:\\IP PROJECT\\TEACHERS MANAGEMENT'

p=input('Enter The Path: ')
path=p.replace("\\", "\\\\")
path=path+"\\\\"

response=True

def create_register():
    data=[]
    df=pd.DataFrame(data,columns=['Teachers ID','Teachers Name','Subject','Date of Joining','Phone NO.','email'])
    df.to_csv(path+'Teachers_Register.csv',index=False)
    print("Teachers_Register CSV is Successfully Created...")
        
def create_attendence_reg():
    data=[]
    df=pd.DataFrame(data,columns=['Teachers ID','T Name','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec','Total Present','Total Working Days','Percentage'])
    df.to_csv(path+'Teachers_Attendence.csv',index=False)
    print("Teachers Attendence CSV is Successfully Created...")

def create_assign_reg():
    data=[]
    df =pd.DataFrame(data,columns=['Class','Eng','Hin','Ip','Acc','Bst','Eco','Mat','Sci','Evs','Sst','Skt'])
    df.loc[len(df.index)]=['Pri',0,0,0,0,0,0,0,0,0,0,0]
    df.loc[len(df.index)]=['Sec',0,0,0,0,0,0,0,0,0,0,0]
    df.loc[len(df.index)]=['Sen',0,0,0,0,0,0,0,0,0,0,0]
    df.to_csv(path+'Teachers_Assignment.csv',index=False)
    print("Teachers_Assignment CSV is Successfully Created...")

def add_teachers():
    df=pd.read_csv(path+'Teachers_Register.csv')
    response=True
    while response==True:
        if df.empty==True:
            tid=int(input("Enter First Teachers ID : "))
        else:
            tid=(df.loc[len(df.index)-1,'Teachers ID'])+1
        tname=input("Enter Teachers Name : ")
        sub=input("Enter Subject of the Teacher : ")
        doj=input("Enter Date of Joining : ")
        pno=int(input("Enter Phone No. : "))
        email=input("Enter Email: ")
        data=[tid,tname,sub,doj,pno,email]
        df.loc[len(df.index)]=data
        df.to_csv(path+'Teachers_Register.csv',index=False)
        print("Teachers Details Succesfully Added and Saved...")
        choice=input("Do you want to add more Teachers ? [y/n] : ")
        if choice=='y' or choice=='Y':
            pass
        elif choice=='n' or choice=='N':
            response=False
        else:
            print("Sorry! Invalid Input.")
            response=False

def add_attendence():
    df1=pd.read_csv(path+'Teachers_Register.csv')
    df2=pd.read_csv(path+'Teachers_Attendence.csv')
    print(df1)
        
    response=True
    while response==True:
        print("1.Update Attendence")
        print("2.Exit To Main Menu")
        choice=input("Enter Your Choice:")
        if choice=="1":
            tid=int(input('Enter Teacher ID from Above List : '))
            if tid in df1['Teachers ID'].values:
                if tid in df2['Teachers ID'].values:
                    row1=int(df2[df2['Teachers ID']==tid].index.values)
                    mon=input("Enter Month : ")
                    month=mon[:3].capitalize()
                    att=int(input("Enter attendence:"))
                    df2.loc[row1,month]=att
                    df2.loc[row1,'Total Present']=df2.loc[row1,'Total Present']+att
                        #tot_att=df2.loc[row1,'Total Present']
                        #tot_wor=df2.loc[row1,'Total Working Days']
                    df2.loc[row1,'Percentage']=(df2.loc[row1,'Total Present']/df2.loc[row1,'Total Working Days'])*100
                    df2.to_csv(path+'Teachers_Attendence.csv',index=False)
                    print('Attendence Successfully Updated...')
                    choice=input("Do you want to update any more attendence? [y/n]: ")
                    if choice=='y' or choice=='Y':
                        pass
                    elif choice=='n' or choice=='N':
                        response=False
                    else:
                        print('Wrong Input....')
                        respose=False
                        break
                    
                else:
                    row=int(df1[df1['Teachers ID']==tid].index.values)
                    tname=df1.loc[row,'Teachers Name']
                    mon=input("Enter Month : ")
                    month=mon[:3].capitalize()
                    att=int(input("Enter attendence:"))
                    df2.loc[len(df2.index)]=[tid,tname,0,0,0,0,0,0,0,0,0,0,0,0,0,300,0]
                    row2=int(df2[df2['Teachers ID']==tid].index.values)
                    df2.loc[row2,month]=att
                    df2.loc[row2,'Total Present']=df2.loc[row2,'Total Present']+att
                    df2.loc[row2,'Percentage']=(df2.loc[row2,'Total Present']/df2.loc[row2,'Total Working Days'])*100
                    df2.to_csv(path+'Teachers_Attendence.csv',index=False)
                    print('Attendence Successfully Updated...')
                    choice=input("Do you want to update any more attendence? [y/n]: ")
                    if choice=='y' or choice=='Y':
                         pass
                    elif choice=='n' or choice=='N':
                        response=False
                    else:
                        print('Wrong Input....')
                        respose=False
                        break
                    
            else:
                    print("NO such Records Found.........Try Again")
        elif choice=="2":
            response=False
            break
        else:
            print("Wrong Input....Please Try Again...")
            
                

def assign_teacher():
    df1=pd.read_csv(path+'Teachers_Register.csv')
    df2=pd.read_csv(path+'Teachers_Assignment.csv')
    print(df1)
    tid=int(input("Enter Teachers ID::"))
    if tid in df1["Teachers ID"].values:
        sub=df1['Subject'][df1['Teachers ID']==tid].values[0]
        sub=sub[:3]
        sub=sub.capitalize()
        cls=input('Enter Class of Teacher [Pri/Sec/Sen]: ')
        cls=cls[:3]
        cls=cls.capitalize()
        if cls in df2['Class'].values:
            row=df2[df2['Class']==cls].index.values[0]
            df2.loc[row,sub]=tid
            df2.to_csv('Teachers_Assignment.csv',index=False)
            print('Teacher Successfully Assigned...')
            
                



def show_register():
    df=pd.read_csv(path+'Teachers_Register.csv')
    print("-----Teachers Register----")
    print(df)
    print("--------------------------")

def show_attendance():
    df1=pd.read_csv(path+'Teachers_Register.csv')
    df2=pd.read_csv(path+'Teachers_Attendence.csv')
    print("------------Teachers Register----------------")
    print(df1)
    print("---------------------------------------------")
    print("------------Attendence Register--------------")
    print(df2)
    print("---------------------------------------------")
        
    response=True
    while response==True:
        print(" 1. To see attendance of teacher")
        print(" 2. To see the total attandance of the teacher")
        print(" 3. To see the Attendance percentage of the teacher")
        print(" 4. Exit")
        ch=input("Enter your choise:")
        if ch=='1':
            tid=int(input("Enter Teachers id :"))
            if tid in df1["Teachers ID"].values:
                    if tid in df2["Teachers ID"].values:
                        row1=int(df2[df2['Teachers ID']==tid].index.values)
                        mon=input("Enter Month : ")
                        month=mon[:3].capitalize()
                        print("The attendance of the teacher of your entered month is :",df2.loc[row1,month])
                    else:
                        print("No such records found in Attendance Register of Teachers....Plz Try Again")
                            
            else:
                print("No such records found in Teachers Register....Plz Try Again")
        elif ch=="2":
            tid=int(input("Enter Teachers id :"))
            if tid in df1["Teachers ID"].values:
                    if tid in df2["Teachers ID"].values:
                        row1=int(df2[df2['Teachers ID']==tid].index.values)
                        print("The total attendance of the teacher is :",df2.loc[row1,'Total Present'])
                    else:
                        print("No such records found in Attendance Register of Teachers....Plz Try Again")
                            
            else:
                print("No such records found in Teachers Register....Plz Try Again")
                    
        elif ch=="3":
            tid=int(input("Enter Teachers id :"))
            if tid in df1["Teachers ID"].values:
                    if tid in df2["Teachers ID"].values:
                        row1=int(df2[df2['Teachers ID']==tid].index.values)
                        print("The total attendance percentage of the teacher is :",df2.loc[row1,'Percentage'])
                    else:
                        print("No such records found in Attendance Register of Teachers....Plz Try Again")
                           
            else:
                print("No such records found in Teachers Register....Plz Try Again")

        elif ch=="4":
            response=False
            break
        else:
            print("Wrong Input....Please Try Again...")
                
                    
        

def show_assign_reg():
    df=pd.read_csv(path+'Teachers_Assignment.csv')
    print("-----Teachers Assignment-----")
    print(df)
    print("-----------------------------")
       


def update_register():
    df=pd.read_csv(path+'Teachers_Register.csv')
    print(df)
    tid=int(input("Enter Teachers ID from the Above Record to Update : "))
    if tid in df['Teachers ID'].values:
            response=True
            while response==True:
                row=int(df[df['Teachers ID']==tid].index.values)
                print("1. Update Name")
                print("2. Update Subject")
                print("3. Update Date of Joining")
                print("4. Update Phone No.")
                print("5. Update Email")
                print("6. Go Back. Nothing to Update")
                choice=input("Enter Your Choice from the Above Menu [1-6]: ")
                if choice=='1':
                    tname=input("Enter New Name for The Selected Teacher : ")
                    df.loc[row,'Teachers Name']=tname
                    df.to_csv(path+'Teachers_Register.csv',index=False)
                    print( "Teachers Name Succesfully Updated...")
                elif choice=='2':
                    sub=input("Enter New Subject for The Selected Teacher : ")
                    df.loc[row,'Subject']=sub
                    df.to_csv(path+'Teachers_Register.csv',index=False)
                    print("Subject Succesfully Updated...")
                elif choice=='3':
                    doj=input("Enter New Date of Joining for The Selected Teacher : ")
                    df.loc[row,'Date of Joining']=doj
                    df.to_csv(path+'Teachers_Register.csv',index=False)
                    print("Date of Joining Succesfully Updated...")
                elif choice=='4':
                    pno=input("Enter New Phone Number for The Selected Teacher : ")
                    df.loc[row,'Phone NO.']=pno
                    df.to_csv(path+'Teachers_Register.csv',index=False)
                    print("Phone Number Succesfully Updated...")
                elif choice=='5':
                    email=input("Enter New email for The Selected Teacher : ")
                    df.loc[row,'email']=email
                    df.to_csv(path+'Teachers_Register.csv',index=False)
                    print("email Succesfully Updated...")
            
                elif choice=='6':
                    print("GO Back Nothing To Update")
                    response=False
                else:
                    print('Invalid input please try again..')
    else:
        print("Sorry! No Such Teachers Records Found...")
        
            
def remove_teachers():
    df=pd.read_csv(path+'Teachers_Register.csv')
    print(df)
    print('---------------------Menu-----------------------')
    print("<...1...>To Remove Data Through Id")
    print("<...2...> Remove Data Through Name")
    print("<...3...> Go Back. Nothing to Remove")
    print('------------------------------------------------')
    choice=input("Enter Your Choice from the Above Menu [1-3]: ")
    if choice=='1':
        tid=int(input("Enter Teachers id  to remove From The Above Table:"))
        if tid in df['Teachers ID'].values:
            row=int(df[df['Teachers ID']==tid].index.values)
            df.drop(row,inplace=True)
            df.to_csv(path+'Teachers_Register.csv',index=False)
            print('Teachers Record Successfully Removed.....')
        else:
            print('Sorry no Such Records Found......')
    elif choice=='2':
             tname=input("Enter Teachers Name to remove from the Above Table:")
             data=tname.split(' ')
             fname=data[0].capitalize()
             lname=data[1].capitalize()
             name2=fname+' '+lname
             print(name2)

             if name2 in df['Teachers Name'].values:
                 row=int(df[df['Teachers Name']==name2].index.values)
                 df.drop(row,inplace=True)
                 df.to_csv(path+'Teachers_Register.csv',index=False)
                 print('Teachers Record Successfully Removed.....')
             else:
                 print('Sorry no Such Records Found......')
    elif choice=='3':
        print('Go. Back Nothing To Remove')
    else:
        print('Invalid Input..Try Again...')

def total_class():
    df1=pd.read_csv(path+'Teachers_Assignment.csv')
    df2=pd.read_csv(path+'Teachers_Attendence.csv')
    print('1. Teacher ID Wise Yearly Total Class Taken ')
    print('2. Exit')
    ch=input('Enter Your Choice [1-2]: ')
    if ch=='1':
        tid=int(input('Enter Teacher ID : '))
        if tid in df1.values:
            if tid in df2.values:
                row=df2[df2['Teachers ID']==tid].index.values[0]
                present=df2.loc[row,'Total Present']
                df3=df1==tid
                count=0
                for i,j in df3.iteritems():
                    for x in j:
                        if x==True:
                            count=count+1
                total_cls=present*count
                print('Total Class Taken By the Selected Teacher is=',total_cls)
                
def att_graph():
    df=pd.read_csv(path+'Teachers_Attendence.csv')
    import matplotlib.pyplot as plt
    x=df["Teachers ID"]
    y=df["Total Present"]
    plt.bar(x,y)
    plt.xlabel("Teachers ID")
    plt.ylabel("Total present")
            
    plt.show()
    

def main():
    while True:
        print("---------------MAIN__MENU---------------")
        print("----------------------------------------")
        print("Press [1] To Create All csv")
        print("Press [2] To Add Teacher")
        print("Press [3] To Add Attendence Of Teacher")
        print("Press [4] To Add Assignment Of Teacher")
        print("Press [5] To Show Register")
        print("Press [6] To Show Attendence")
        print("Press [7] To Show Assignment Of Teacher")
        print("Press [8] To Update Rregister ")
        print("Press [9] To Remove Teachers from Register")
        print("Press [10]To show the Total class taken of a teacher ")
        print("Press [11]To show the Graph of Attendence") 
        print("Press [12] To Exit")
        ch=input("Enter your choice:")
        if ch=='1':
            create_register()
            create_attendence_reg()
            create_assign_reg()
            print("all csv created")
        elif ch=='2':
            add_teachers()
        elif ch=='3':
            add_attendence()
        elif ch=='4':
            assign_teacher()
        elif ch=='5':
            show_register()
        elif ch=='6':
            show_attendance()
        elif ch=='7':
            show_assign_reg()
        elif ch=='8':
            update_register()
        elif ch=='9':
            remove_teachers()
        elif ch=='10':
            total_class()
        elif ch=='11':
            att_graph()
        elif ch=='12':
            print("Programme Closed...")
            respose=False
            break
        else:
            print("Wrong input plzz try again....")
        

main()


