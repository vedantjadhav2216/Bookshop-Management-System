<div align="center">

# 📚 Bookshop Management System

### A CLI-based Bookshop Management System built with Python & MySQL

<p>
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql" alt="MySQL">
  <img src="https://img.shields.io/badge/CLI-Application-green?style=for-the-badge" alt="CLI">
  <img src="https://img.shields.io/badge/CRUD-Operations-purple?style=for-the-badge" alt="CRUD">
</p>

<p>
  <b>Book Management • User Management • Authentication • Search • Sorting • MySQL Database</b>
</p>

</div>

---

## 📌 About The Project

**Bookshop Management System** is a command-line application developed using **Python** and **MySQL**.

The system is designed to manage books and users through separate **Admin** and **User** modules.

Administrators can perform complete book and user management operations, while users can browse, search and sort available books and register for an account.

The project demonstrates practical implementation of:

* Python programming
* MySQL database integration
* CRUD operations
* User authentication
* Database connectivity
* Search and sorting operations
* Command-line application development

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 👨‍💼 Admin Features

* 🔐 Admin Login
* ➕ Add New Book
* 📋 Display All Books
* 🔎 Search Book by ID
* ✏️ Update Book Details
* 🗑️ Delete Book
* 💰 Sort Books by Price
* 👤 Create New User
* 📋 Display All Users
* ✅ Approve User
* ❌ Delete User

</td>

<td width="50%">

### 👤 User Features

* 🔐 User Login
* 📚 Display Books
* 🔎 Search Book
* 💰 Sort Books by Price
* 📝 Register New User

</td>
</tr>
</table>

---

## 🛠️ Technologies Used

<table>
<tr>
<th>Technology</th>
<th>Purpose</th>
</tr>

<tr>
<td>🐍 Python 3</td>
<td>Application development</td>
</tr>

<tr>
<td>🗄️ MySQL</td>
<td>Database management and data storage</td>
</tr>

<tr>
<td>🔌 mysql-connector-python</td>
<td>Connecting Python application with MySQL</td>
</tr>

<tr>
<td>💻 CLI</td>
<td>Command-line user interface</td>
</tr>

</table>

---

## 📂 Project Structure

```text
Bookshop-Management-System/
│
├── 📄 bookshop.py
├── 📖 README.md
└── 📁 screenshots/
    ├── login.png
    ├── admin-menu.png
    ├── user-menu.png
    ├── book-management.png
    └── user-management.png
---

## 🗄️ Database Design

### Database

```text
bookshop
```

### 📚 `book` Table

| Column    | Data Type   | Description                 |
| --------- | ----------- | --------------------------- |
| `bid`     | INT         | Primary Key, Auto Increment |
| `bname`   | VARCHAR(50) | Book Name                   |
| `bauthor` | VARCHAR(50) | Author Name                 |
| `bpub`    | VARCHAR(50) | Publisher                   |
| `bqty`    | INT         | Book Quantity               |
| `bprice`  | INT         | Book Price                  |
| `btotal`  | FLOAT       | Total Value                 |

### 👤 `user` Table

| Column    | Data Type   | Description                 |
| --------- | ----------- | --------------------------- |
| `uid`     | INT         | Primary Key, Auto Increment |
| `uname`   | VARCHAR(20) | Username                    |
| `upass`   | VARCHAR(20) | Password                    |
| `utype`   | VARCHAR(20) | User Type                   |
| `ustatus` | VARCHAR(50) | Account Status              |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/vedantjadhav2216/Bookshop-Management-System.git
```

Navigate into the project:

```bash
cd Bookshop-Management-System
```

---

### 2️⃣ Install Required Package

Install the MySQL connector:

```bash
pip install mysql-connector-python
```

Verify the installation:

```bash
pip show mysql-connector-python
```

---

## 🗃️ Database Setup

Open **MySQL / MySQL Workbench** and execute the following SQL:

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

## 🔐 Create Default Admin Account

Insert the default administrator account:

```sql
INSERT INTO user(uname, upass, utype, ustatus)
VALUES ('admin', '123', 'admin', 'y');
```

### Default Credentials

| Role        | Username | Password |
| ----------- | -------- | -------- |
| 👨‍💼 Admin | `admin`  | `123`    |

> ⚠️ The default password is intended only for local/demo use. A production application should use password hashing and secure credential storage.

---

## 🔧 Database Configuration

Before running the application, make sure the MySQL connection settings inside `bookshop.py` match your local MySQL configuration.

Typical configuration:

```python
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="bookshop"
)
```

Replace:

```text
YOUR_MYSQL_PASSWORD
```

with your local MySQL password.

> 🔒 Do not upload real database passwords to GitHub. For a production project, use environment variables such as `.env`.

---

## ▶️ Run the Project

Run the following command:

```bash
python bookshop.py
```

If your system uses `python3`:

```bash
python3 bookshop.py
```

---

## 📋 Main Menu

```text
========================================
       BOOKSHOP MANAGEMENT SYSTEM
========================================

1. Admin Login
2. User Login
3. Register New User
4. Quit
```

---

## 👨‍💼 Admin Module

After successful admin authentication, the administrator can manage books and users.

### Book Management

```text
➕ Add Book
📋 Display Books
🔎 Search Book
✏️ Update Book
🗑️ Delete Book
💰 Sort Books by Price
```

### User Management

```text
👤 Create User
📋 Display Users
✅ Approve User
❌ Delete User
```

---

## 👤 User Module

Registered users can:

```text
📚 Display Books
🔎 Search Book
💰 Sort Books by Price
```

New users can register through:

```text
3. Register New User
```

---

## 🔄 CRUD Operations

The project implements CRUD operations for book management.

| Operation | Implementation                     |
| --------- | ---------------------------------- |
| 🟢 Create | Add Book / Create User             |
| 🔵 Read   | Display Books / Users              |
| 🟡 Update | Update Book Details / Approve User |
| 🔴 Delete | Delete Book / Delete User          |

---

## 🔍 Search & Sorting

### Search

Books can be searched using their unique:

```text
Book ID (bid)
```

### Sorting

Books can be sorted according to their:

```text
Book Price (bprice)
```

This demonstrates the use of **database queries and sorting operations** within the application.

---

## 🔐 Authentication & User Management

The application supports multiple user types:

```text
Admin
  │
  ├── Manage Books
  ├── Manage Users
  └── Approve Users

User
  │
  ├── View Books
  ├── Search Books
  └── Sort Books
```

---

## 🔮 Future Improvements

The current application is CLI-based. The following features can be added in future versions:

* 🖥️ GUI using Tkinter
* 🔐 Password Hashing
* 📖 Book Issue & Return System
* 💰 Fine Calculation
* 🏷️ Book Category Management
* 📊 Report Generation
* 📦 Inventory Management
* 📷 Barcode / QR Code Support
* 🌐 Web-Based Interface
* 🔑 Environment-Based Configuration
* 🛡️ Better Input Validation

---

## 🎯 Learning Outcomes

This project helped demonstrate practical knowledge of:

* ✅ Python Programming
* ✅ MySQL Database
* ✅ Python-MySQL Connectivity
* ✅ SQL Queries
* ✅ CRUD Operations
* ✅ Authentication
* ✅ User Management
* ✅ Search Operations
* ✅ Sorting
* ✅ Command-Line Application Development

---

## 👨‍💻 Author

<div align="center">

### Vedant Jadhav

<p>Python Developer | Full Stack Developer</p>

<a href="https://github.com/vedantjadhav2216">
  <img src="https://img.shields.io/badge/GitHub-Profile-black?style=for-the-badge&logo=github" alt="GitHub">
</a>

<a href="https://linkedin.com/in/vedant-jadhav2216">
  <img src="https://img.shields.io/badge/LinkedIn-Profile-blue?style=for-the-badge&logo=linkedin" alt="LinkedIn">
</a>

</div>

---

## ⭐ Support

If you found this project useful, consider giving the repository a ⭐ on GitHub.

<div align="center">

### 📚 Manage Books. Manage Users. Simplify Bookshop Operations. 🐍

</div>

---

## 📄 License

This project is created for **educational and learning purposes**.
