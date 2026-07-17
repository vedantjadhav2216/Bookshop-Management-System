# 📚 Bookshop Management System

A simple **Bookshop Management System** developed using **Python** and **MySQL**. This project provides features for managing books and users through a command-line interface (CLI).

---

## 🚀 Features

### 👨‍💼 Admin Features
- Admin Login
- Add New Book
- Display All Books
- Search Book by ID
- Update Book Details
- Delete Book
- Sort Books by Price
- Create New User
- Display All Users
- Approve User
- Delete User

### 👤 User Features
- User Login
- Display Books
- Search Book
- Sort Books by Price
- Register New User

---

## 🛠️ Technologies Used

- Python 3
- MySQL
- mysql-connector-python

---

## 📂 Project Structure

```
Bookshop-Management-System/
│
├── bookshop.py          # Main Python Program
├── README.md            # Project Documentation
```

---

## 🗄️ Database Structure

### Database Name

```
bookshop
```

### Table: `book`

| Column | Type |
|---------|------|
| bid | INT (Primary Key, Auto Increment) |
| bname | VARCHAR(50) |
| bauthor | VARCHAR(50) |
| bpub | VARCHAR(50) |
| bqty | INT |
| bprice | INT |
| btotal | FLOAT |

### Table: `user`

| Column | Type |
|---------|------|
| uid | INT (Primary Key, Auto Increment) |
| uname | VARCHAR(20) |
| upass | VARCHAR(20) |
| utype | VARCHAR(20) |
| ustatus | VARCHAR(50) |

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Bookshop-Management-System.git
```

### Install Required Package

```bash
pip install mysql-connector-python
```

---

## 🗃️ Create Database

```sql
CREATE DATABASE bookshop;

USE bookshop;

CREATE TABLE book(
    bid INT AUTO_INCREMENT PRIMARY KEY,
    bname VARCHAR(50),
    bauthor VARCHAR(50),
    bpub VARCHAR(50),
    bqty INT,
    bprice INT,
    btotal FLOAT
);

CREATE TABLE user(
    uid INT AUTO_INCREMENT PRIMARY KEY,
    uname VARCHAR(20),
    upass VARCHAR(20),
    utype VARCHAR(20),
    ustatus VARCHAR(50)
);
```

---

## 👤 Default Admin Account

Insert an admin account before running the project.

```sql
INSERT INTO user(uname,upass,utype,ustatus)
VALUES('admin','123','admin','y');
```

---

## ▶️ Run the Project

```bash
python bookshop.py
```

---

## 📋 Main Menu

```
1. Admin Login
2. User Login
3. Register New User
4. Quit
```

---

## 📸 Project Modules

- User Authentication
- Book Management
- User Management
- Search Operation
- Update Operation
- Delete Operation
- Sorting
- Registration System

---

## 🔮 Future Improvements

- GUI using Tkinter
- Password Encryption
- Book Issue & Return
- Fine Calculation
- Category Management
- Report Generation
- Barcode Support

---

## 👨‍💻 Author

**Vedant Jadhav**

---

## 📄 License

This project is created for educational and learning purposes.