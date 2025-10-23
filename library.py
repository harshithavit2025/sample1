import mysql.connector
mydb=mysql.connector.connect(host='localhost',user='root',passwd='h2007',database='library')
myc=mydb.cursor()
def main():
    print("welcome~")
    print("1.add book")
    print("2.issue book")
    print("3.return book")
    print("4.report menu")
    print("5.delete book")
    print("6.display book")
    ch=int(input("choose what you want to do:"))
    if ch==1:
        addbook()
    elif ch==2:
        issuebk()
    elif ch==3:
        returnbk()
    elif ch==4:
        print("REPORT MENU \n 1) Issued books \n 2) Returned books \n 3) Return to main menu")
        c=int(input("choose the required number:"))
        if c==1:
            report_issued()
        elif c==2:
            report_returned()
        elif c==3:
            main()
        else:
            print("! invalid choice ! \n redirecting back to main menu...")
            main()
    elif ch==5:
        delbooks()
    elif ch==6:
        disbooks()
    else:
        print("! invalid choice ! \n try again...")
        main()
    
def addbook():
    bkn=input("enter book name:")
    author=input("enter author name:")
    bkcode=input("enter book code:")
    tot=int(input("enter total no. of books:"))
    genre=input("enter category/genre:")
    query="insert into books values('{}','{}','{}',{},'{}')".format(bkn,author,bkcode,tot,genre)
    myc.execute(query)
    print("book(s) added successfully!")
    mydb.commit()
    then=input("\n\n Press enter to continue\n\n")
    main()
    
def issuebk():
    name=input("enter your name:")
    regno=input("enter registered mobile number:")
    bkcode=input("enter book code:")
    idate=input("enter date of issue:")
    query="insert into issue values('{}',{},'{}','{}')".format(name,regno,bkcode,idate)
    myc.execute(query)
    mydb.commit()
    print("book successfully issued to:",name)
    then=input("\n\n Press enter to continue\n\n")
    main()

def returnbk():
    name=input("enter your name:")
    regno=input("enter registered mobile number:")
    bkcode=input("enter book code:")
    rdate=input("enter date of return:")
    query="insert into return_ values('{}',{},'{}','{}')".format(name,regno,bkcode,rdate)
    myc.execute(query)
    mydb.commit()
    print("book successfully returned by:",name)
    then=input("\n\n Press enter to continue\n\n")
    main()

def report_issued():
    query='select * from issue;'
    myc.execute(query)
    rec=myc.fetchall()
    for i in rec:
        print(i)
    then=input("\n\n Press enter to continue\n\n")
    main()

def report_returned():
    query='select * from return_;'
    myc.execute(query)
    rec=myc.fetchall()
    for i in rec:
        print(i)
    then=input("\n\n Press enter to continue\n\n")
    main()

def disbooks():
    query='select * from books;'
    myc.execute(query)
    rec=myc.fetchall()
    for i in rec:
        print("book name:",i[0])
        print("author:",i[1])
        print("book code:",i[2])
        print("total:",i[3])
        print("genre:",i[4])
    then=input("\n\n Press enter to continue\n\n")
    main()
    
def delbooks():
    c=input("enter book code:")
    query='delete from books where bookcode=%s'
    myc.execute(query,(c,))
    mydb.commit()
    print("book deleted successfully~")
    then=input("\n\n Press enter to continue\n\n")
    main()
main()
