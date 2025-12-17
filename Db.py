# ==========================================
# Импорт библиотек
# ==========================================

import tkinter as tk  # библиотека для создания графического интерфейса
import sqlite3  # библиотека для работы с SQLite


# ==========================================
# Подключение к базе данных
# ==========================================

def connect_db():
    """
    Подключаемся к базе данных.
    Файл базы данных должен лежать рядом с этим файлом.
    """
    return sqlite3.connect("northwind.db")  # Изменено на northwind.db


# ==========================================
# Выполнение SELECT-запроса
# ==========================================

def run_select(query):
    """
    Выполняет SELECT-запрос и возвращает результат
    """
    conn = connect_db()  # подключаемся к БД
    cursor = conn.cursor()  # создаём курсор

    cursor.execute(query)  # выполняем SQL-запрос
    result = cursor.fetchall()  # получаем результат

    conn.close()  # закрываем соединение
    return result


# ==========================================
# Функции для кнопок
# ==========================================

def select_1():
    """
    SELECT-запрос №1: Основная информация о продуктах
    """
    output.delete(1.0, tk.END)  # очищаем поле вывода

    query = "SELECT ProductID, ProductName, UnitPrice, UnitsInStock FROM Products LIMIT 10;"

    result = run_select(query)

    # Заголовок
    output.insert(tk.END, "ProductID | ProductName | Price | Stock\n")
    output.insert(tk.END, "-" * 50 + "\n")

    for row in result:
        output.insert(tk.END, f"{row[0]:<10} | {row[1]:<30} | {row[2]:<6} | {row[3]}\n")


def select_2():
    """
    SELECT-запрос №2: Заказы по клиентам
    """
    output.delete(1.0, tk.END)

    query = """SELECT Customers.CustomerID, Customers.CompanyName, 
               COUNT(Orders.OrderID) as OrderCount 
               FROM Customers 
               LEFT JOIN Orders ON Customers.CustomerID = Orders.CustomerID 
               GROUP BY Customers.CustomerID 
               ORDER BY OrderCount DESC 
               LIMIT 10;"""

    result = run_select(query)

    output.insert(tk.END, "CustomerID | CompanyName | Orders\n")
    output.insert(tk.END, "-" * 50 + "\n")

    for row in result:
        output.insert(tk.END, f"{row[0]:<10} | {row[1]:<25} | {row[2]}\n")


def select_3():
    """
    SELECT-запрос №3: Сотрудники и их заказы
    """
    output.delete(1.0, tk.END)

    query = """SELECT Employees.EmployeeID, Employees.FirstName || ' ' || Employees.LastName as FullName, 
               Employees.Title, COUNT(Orders.OrderID) as OrdersCount 
               FROM Employees 
               LEFT JOIN Orders ON Employees.EmployeeID = Orders.EmployeeID 
               GROUP BY Employees.EmployeeID 
               ORDER BY OrdersCount DESC;"""

    result = run_select(query)

    output.insert(tk.END, "EmployeeID | FullName | Title | Orders\n")
    output.insert(tk.END, "-" * 60 + "\n")

    for row in result:
        output.insert(tk.END, f"{row[0]:<10} | {row[1]:<20} | {row[2]:<15} | {row[3]}\n")


def select_4():
    """
    SELECT-запрос №4: Категории продуктов
    """
    output.delete(1.0, tk.END)

    query = """SELECT Categories.CategoryID, Categories.CategoryName, 
               COUNT(Products.ProductID) as ProductCount 
               FROM Categories 
               LEFT JOIN Products ON Categories.CategoryID = Products.CategoryID 
               GROUP BY Categories.CategoryID 
               ORDER BY ProductCount DESC;"""

    result = run_select(query)

    output.insert(tk.END, "CategoryID | CategoryName | Products\n")
    output.insert(tk.END, "-" * 50 + "\n")

    for row in result:
        output.insert(tk.END, f"{row[0]:<10} | {row[1]:<20} | {row[2]}\n")


def select_5():
    """
    SELECT-запрос №5: Поставщики
    """
    output.delete(1.0, tk.END)

    query = """SELECT SupplierID, CompanyName, ContactName, 
               Country, Phone 
               FROM Suppliers 
               ORDER BY Country, CompanyName;"""

    result = run_select(query)

    output.insert(tk.END, "SupplierID | CompanyName | Contact | Country | Phone\n")
    output.insert(tk.END, "-" * 70 + "\n")

    for row in result:
        output.insert(tk.END, f"{row[0]:<10} | {row[1]:<20} | {row[2]:<15} | {row[3]:<10} | {row[4]}\n")


def select_6():
    """
    SELECT-запрос №6: Детали заказов с информацией о продуктах
    """
    output.delete(1.0, tk.END)

    query = """SELECT Orders.OrderID, Orders.OrderDate, 
               Customers.CompanyName, 
               Products.ProductName, 
               [Order Details].UnitPrice, [Order Details].Quantity 
               FROM Orders 
               JOIN Customers ON Orders.CustomerID = Customers.CustomerID 
               JOIN [Order Details] ON Orders.OrderID = [Order Details].OrderID 
               JOIN Products ON [Order Details].ProductID = Products.ProductID 
               ORDER BY Orders.OrderDate DESC 
               LIMIT 15;"""

    result = run_select(query)

    output.insert(tk.END, "OrderID | OrderDate | Customer | Product | Price | Quantity\n")
    output.insert(tk.END, "-" * 80 + "\n")

    for row in result:
        output.insert(tk.END, f"{row[0]:<7} | {row[1]:<12} | {row[2]:<20} | {row[3]:<20} | {row[4]:<6} | {row[5]}\n")


# ==========================================
# Создание окна
# ==========================================

window = tk.Tk()
window.title("SELECT-запросы к базе данных Northwind")
window.geometry("700x500")  # Увеличим размер окна

# ==========================================
# Кнопки
# ==========================================

tk.Button(window, text="1. Продукты", command=select_1, width=20).pack(pady=3)
tk.Button(window, text="2. Клиенты и заказы", command=select_2, width=20).pack(pady=3)
tk.Button(window, text="3. Сотрудники", command=select_3, width=20).pack(pady=3)
tk.Button(window, text="4. Категории", command=select_4, width=20).pack(pady=3)
tk.Button(window, text="5. Поставщики", command=select_5, width=20).pack(pady=3)
tk.Button(window, text="6. Детали заказов", command=select_6, width=20).pack(pady=3)

# ==========================================
# Поле вывода результата
# ==========================================

output = tk.Text(window, height=20, width=85)
output.pack(pady=10)

# ==========================================
# Запуск программы
# ==========================================

window.mainloop()