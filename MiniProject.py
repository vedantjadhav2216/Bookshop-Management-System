import os
import mysql.connector
def checkuser():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		name=input("Enter the username:")
		pass1=input("Enter the password:")
		type1=input("Enter the type of user(admin/user):")
		query="select * from user where uname=%s and upass=%s and utype=%s and ustatus=%s"
		data=(name,pass1,type1,"y")
		cur.execute(query,data)
		for rec in cur:
			con.close()
			return 1
		con.close()
		return 0
	except:
		print("Exception Occured in check user module")
		
def createuser():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		name=input("Enter the username:")
		pass1=input("Enter the password:")
		type1=input("Enter the type of user(admin/user):")
		query="insert into user(uname,upass,utype,ustatus) values(%s,%s,%s,%s)"
		data=(name,pass1,type1,"y")
		cur.execute(query,data)
		con.commit()
		con.close()
		print("User Created Successfully")
	except:
		print("Exception Occured in create user module")
		con.rollback()

def add():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		name=input("Enter the book name:")
		auth=input("Enter the book author name:")
		pub=input("Enter the name of book publication:")
		qty=int(input("Enter the book quantity:"))
		price=int(input("Enter the book price:"))
		total=qty*price
		query="insert into book(bname, bauthor, bpub, bqty, bprice, btotal)values(%s,%s,%s,%s,%s,%s)"
		data=(name,auth,pub,qty,price,total)
		cur.execute(query,data)
		con.commit()
		con.close()
		print("Book Record Added Successfully")
	except:
		print("Exception Occured Unable To Add")
		con.rollback()

def display():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		query="select * from book"
		cur.execute(query)
		cnt=0
		for rec in cur:
			if(cnt==0):
				print("--------------------------------------------------")
				print("Book Information")
				print("--------------------------------------------------")
				print("ID  Name  Author  Pub  Qty  Price  Total")
				print("--------------------------------------------------")
			print(" ",rec[0]," ",rec[1]," ",rec[2]," ",rec[3]," ",rec[4]," ",rec[5]," ",rec[6])
			cnt=cnt+1
		print("--------------------------------------------------")
		print("Total Record:",cnt)
		print("--------------------------------------------------")
		con.close()
	except:
		print("Exception Occured in Display User module")
		con.rollback()

def search():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		id1=int(input("Enter Book Id to Serach The Record:"))
		query="select * from book where bid=%s"
		data=(id1,)
		cur.execute(query, data)
		cnt=0
		for rec in cur:
			if(cnt==0):
				print("--------------------------------------------------")
				print("Book Information")
				print("--------------------------------------------------")
				print("ID  Name  Author  Pub  Qty  Price  Total")
				print("--------------------------------------------------")
			print(" ",rec[0]," ",rec[1]," ",rec[2]," ",rec[3]," ",rec[4]," ",rec[5]," ",rec[6])
			cnt=cnt+1
		print("--------------------------------------------------")
		print("Total Record:",cnt)
		print("--------------------------------------------------")
		con.close()
	except:
		print("Exception Occured in Display User module")
		con.rollback()

def update():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		id1=int(input("Enter book id to update record:"))
		name=input("Enter the book name:")
		auth=(input("Enter the book author name:"))
		pub=input("Enter the name of book publication:")
		qty=int(input("Enter the book quantity:"))
		price=int(input("Enter the book price:"))
		total=qty*price
		query="update book set bname=%s,bauthor=%s, bpub=%s, bqty=%s, bprice=%s, btotal=%s where bid=%s"
		data=(name, auth, pub, qty, price, total, id1)
		cur.execute(query,data)
		con.commit()
		con.close()
		print("Record Updated Successfully")
	except:
		print("Exception Occured in check user module")
		con.rollback()

def deletebook():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		id1=int(input("Enter the User Id to Delete the Book:"))
		query="delete from book where bid=%s"
		data=(id1,)
		cur.execute(query,data)
		con.commit()
		con.close()
		print("Book Deleted Successfully")
	except:
		print("Exception Occured in Delete module")
		con.rollback()

def sort():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()		
		query="select * from book order by bprice asc"
		cur.execute(query)
		cnt=0
		for rec in cur:
			if(cnt==0):
				print("--------------------------------------------------")
				print("Book Information")
				print("--------------------------------------------------")
				print("ID  Name  Author  Pub  Qty  Price  Total")
				print("--------------------------------------------------")
			print(" ",rec[0]," ",rec[1]," ",rec[2]," ",rec[3]," ",rec[4]," ",rec[5]," ",rec[6])
			cnt=cnt+1
		print("--------------------------------------------------")
		print("Total Record:",cnt)
		print("--------------------------------------------------")
		con.close()
	except:
		print("Exception Occured in Sort module")
		con.rollback()

def displayuser():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		query="select * from user"
		cur.execute(query)
		cnt=0
		for rec in cur:
			if(cnt==0):
				print("--------------------------------------------------")
				print("User Information")
				print("--------------------------------------------------")
				print("UID  Uname  Upassword  UType  Ustatus")
				print("--------------------------------------------------")
			print(" ",rec[0]," ",rec[1]," ",rec[2]," ",rec[3]," ",rec[4])
			cnt=cnt+1
		print("--------------------------------------------------")
		print("Total Users:",cnt)
		print("--------------------------------------------------")
		con.close()
	except:
		print("Exception Occured in Display module")
		con.rollback()

def approveuser():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		id1=int(input("Enter the User Id to Approved the User:"))
		query="update user set ustatus=%s where uid=%s"
		data=("y",id1)
		cur.execute(query,data)
		con.commit()
		con.close()
		print("User Approved Successfully")
	except:
		print("Exception Occured in Approve module")
		con.rollback()

def deleteuser():
	try:
		con=mysql.connector.connect(host="localhost",user="root",passwd="vjmysql@123",database="bookshop")
		cur=con.cursor()
		id1=int(input("Enter the User Id to Delete the User:"))
		query="delete from user where uid=%s"
		data=(id1,)
		cur.execute(query,data)
		con.commit()
		con.close()
		print("User Deleted Successfully")
	except:
		print("Exception Occured in Delete module")
		con.rollback()


while(True):
	os.system("clS")
	print("Welcome to Bookshop Management System")
	print("--------------------------------------------------")
	print("\tLogin Section")
	print("--------------------------------------------------")
	print("1. Admin Login")
	print("2. User Login")
	print("3. Register New User")
	print("4. Quit")
	print("--------------------------------------------------")
	choice=int(input("Enter your choice(1-4):"))
	print("--------------------------------------------------")
	if(choice==1):
		x=checkuser()
		if x==1:
			while(True):
				os.system("clear")
				print("Welcome to Admin Login Section")
				print("--------------------------------------------------")
				print("\tAdmin Login")
				print("--------------------------------------------------")
				print("1. Add Record")
				print("2. Display Record")
				print("3. Search Record")
				print("4. Update Record")
				print("5. Delete Record")
				print("6. Sort Record")
				print("7. Create User")
				print("8. Display User")
				print("9. Approve User")
				print("10.Delete User")
				print("11.Logout")
				print("--------------------------------------------------")
				choice=int(input("Enter your choice(1-11):"))
				print("--------------------------------------------------")
				if(choice==1):
					add()
					
				elif(choice==2):
					display()
					
				elif(choice==3):
					search()

				elif(choice==4):
					update()

				elif(choice==5):
					deletebook()
					
				elif(choice==6):
					sort()

				elif(choice==7):
					createuser()

				elif(choice==8):
					displayuser()
					
				elif(choice==9):
					approveuser()

				elif(choice==10):
					deleteuser()
					
				elif(choice==11):
					exit(0)
				else:
					print("Invalid Choice")
				ch=input("Do you want to continue in Admin Login Section(Y/N):")
				if(ch=='n'):
					break
		else:
			print("Please enter correct Admin Username and Password")
	elif(choice==2):
		x=1
		if x==1:
			while(True):
				os.system("clear")
				print("Welcome to User Login Section")
				print("--------------------------------------------------")
				print("\tUser Login")
				print("--------------------------------------------------")
				print("1. Display Record")
				print("2. Search Record")
				print("3. Sort Record")
				print("4. Logout")
				print("--------------------------------------------------")
				choice=int(input("Enter your choice(1-4):"))
				print("--------------------------------------------------")
				if(choice==1):
					display()

				elif(choice==2):
					search()

				elif(choice==3):
					sort()

				elif(choice==4):
					exit(0)
				else:
					print("Invalid Choice")
				ch=input("Do you want to continue in User Login Section(Y/N):")
				if(ch=='n'):
					break
		else:
			print("Please enter correct User Username and Password")
		pass
	elif(choice==3):
		createuser()
	elif(choice==4):
		exit(0)
	else:
		print("Invalid Choice")
	ch=input("Do you want to continue in Login Section(Y/N):")
	if(ch=='n'):
		break
		