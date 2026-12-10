#1
class Movie:
    def __init__(self, title, director, release_year):
        self.title = title
        self.director = director
        self.release_year = release_year

movie1 = Movie("Bahubali", "SSR", 2015)
movie2 = Movie("Bahubali 2", "SSR", 2017)

print(movie1.title, movie1.director, movie1.release_year)
print(movie2.title, movie2.director, movie2.release_year)
#2
class Laptop:
    def __init__(self, brand, ram, storage):
        self.brand = brand
        self.ram = ram
        self.storage = storage

    def display_specs(self):
        print("Brand:", self.brand)
        print("RAM:", self.ram)
        print("Storage:", self.storage)


lap = Laptop("DELL", "32GB", "1TB")
lap.display_specs()
#3
class MenuItem:
    def __init__(self,item_name,price):
        self.item_name=item_name
        self.price=price
    def display_item(self):
        print("item name:",self.item_name)
        print("price:",self.price)
item1=MenuItem("Biryani","300")
item2=MenuItem("shawrma","200")
item3=MenuItem("gulab","100")
item1.display_item()
item2.display_item()
item3.display_item()
#4
class BookItem:
    def __init__(self,Book,quantity):
        self.Book=Book
        self.quantity=quantity
    def display_stock(self):
        print("Book:",self.Book)
        print("quantity:",self.quantity)
book1=BookItem("Python",20)
book2=BookItem("C++",15)
book1.display_stock()
book2.display_stock()
#5
class ElectricityBill:
    def __init__(self, customer_name, units_consumed):
        self.customer_name = customer_name
        self.units_consumed = units_consumed

    def calculate_bill(self):
        rate_per_unit = 8
        total_bill = self.units_consumed * rate_per_unit

        print("Customer:", self.customer_name)
        print("Units consumed:", self.units_consumed)
        print("Total Bill:", total_bill)


customer1 = ElectricityBill("Siddhartha", 150)
customer1.calculate_bill()
#6
class Ticket:
    def __init__(self, passenger_name, destination, fare):
        self.passenger_name = passenger_name
        self.destination = destination
        self.fare = fare

    def display_ticket(self):
        print("Passenger:", self.passenger_name)
        print("Destination:", self.destination)
        print("Fare:", self.fare)


ticket1 = Ticket("Siddhartha", "Hyderabad", 1500)
ticket2 = Ticket("Rahul", "Bangalore", 2000)

ticket1.display_ticket()
print()
ticket2.display_ticket()
#7
class ExamResult:
    def __init__(self, student_name, marks1, marks2, marks3):
        self.student_name = student_name
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3

    def calculate_total(self):
        return self.marks1 + self.marks2 + self.marks3

    def calculate_average(self):
        return self.calculate_total() / 3

    def display_result(self):
        print("Student:", self.student_name)
        print("Total Marks:", self.calculate_total())
        print("Average Marks:", self.calculate_average())


student1 = ExamResult("Siddhartha", 85, 90, 95)

student1.display_result()
#8
class CartItem:
    def __init__(self, product_name, unit_price, quantity):
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity

    def calculate_total(self):
        return self.unit_price * self.quantity

    def display_item(self):
        print("Product:", self.product_name)
        print("Unit Price:", self.unit_price)
        print("Quantity:", self.quantity)
        print("Total Cost:", self.calculate_total())


item1 = CartItem("Laptop", 50000, 2)
item2 = CartItem("Mouse", 500, 3)

item1.display_item()
print()
item2.display_item()
#9
class DigitalWallet:
    def __init__(self, balance):
        self.__balance = balance

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Money added successfully")
        else:
            print("Invalid amount")

    def spend_money(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Payment successful")

    def display_balance(self):
        print("Current Balance:", self.__balance)


wallet = DigitalWallet(1000)

wallet.add_money(500)
wallet.spend_money(200)
wallet.display_balance()
#10
class Attendance:
    def __init__(self, attended_classes):
        self.__attended_classes = attended_classes

    def mark_attendance(self):
        self.__attended_classes += 1
        print("Attendance marked successfully")

    def display_attendance(self):
        print("Total attended classes:", self.__attended_classes)


student1 = Attendance(10)

student1.mark_attendance()
student1.mark_attendance()
student1.display_attendance()
#11
class EmployeeLeave:
    def __init__(self, leave_balance):
        self.__leave_balance = leave_balance

    def request_leave(self, days):
        if days <= 0:
            print("Invalid leave request")
        elif days > self.__leave_balance:
            print("Insufficient leave balance")
        else:
            self.__leave_balance -= days
            print("Leave approved")

    def display_balance(self):
        print("Remaining Leave:", self.__leave_balance)


emp1 = EmployeeLeave(20)

emp1.request_leave(5)
emp1.display_balance()

emp1.request_leave(18)
emp1.display_balance()
#12
class Appliance:
    def __init__(self, brand, power_rating):
        self.brand = brand
        self.power_rating = power_rating


class WashingMachine(Appliance):
    def __init__(self, brand, power_rating, capacity):
        super().__init__(brand, power_rating)
        self.capacity = capacity

    def display(self):
        print("Brand:", self.brand)
        print("Power:", self.power_rating)
        print("Capacity:", self.capacity)


class Microwave(Appliance):
    def __init__(self, brand, power_rating, cooking_modes):
        super().__init__(brand, power_rating)
        self.cooking_modes = cooking_modes

    def display(self):
        print("Brand:", self.brand)
        print("Power:", self.power_rating)
        print("Cooking Modes:", self.cooking_modes)


machine = WashingMachine("LG", "2000W", "7KG")
microwave = Microwave("Samsung", "1200W", 5)

machine.display()
print()
microwave.display()
#13
class LibraryMember:
    def __init__(self, member_name, membership_id):
        self.member_name = member_name
        self.membership_id = membership_id


class RegularMember(LibraryMember):
    def __init__(self, member_name, membership_id):
        super().__init__(member_name, membership_id)
        self.borrowing_limit = 3

    def display(self):
        print("Name:", self.member_name)
        print("ID:", self.membership_id)
        print("Borrowing Limit:", self.borrowing_limit)


class PremiumMember(LibraryMember):
    def __init__(self, member_name, membership_id):
        super().__init__(member_name, membership_id)
        self.borrowing_limit = 10

    def display(self):
        print("Name:", self.member_name)
        print("ID:", self.membership_id)
        print("Borrowing Limit:", self.borrowing_limit)


member1 = RegularMember("Siddhartha", 101)
member2 = PremiumMember("Rahul", 102)

member1.display()
print()
member2.display()
#14
class Course:
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration


class OnlineCourse(Course):
    def __init__(self, course_name, duration, platform):
        super().__init__(course_name, duration)
        self.platform = platform

    def display(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration)
        print("Platform:", self.platform)


class ClassroomCourse(Course):
    def __init__(self, course_name, duration, location):
        super().__init__(course_name, duration)
        self.location = location

    def display(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration)
        print("Location:", self.location)


online = OnlineCourse("GenAI", "6 Months", "Udemy")

classroom = ClassroomCourse("Python", "3 Months", "Hyderabad")

online.display()
print()
classroom.display()
#15
class EmailNotification:
    def send(self):
        print("Sending notification through Email")


class SMSNotification:
    def send(self):
        print("Sending notification through SMS")


class AppNotification:
    def send(self):
        print("Sending notification through Mobile App")


notifications = [
    EmailNotification(),
    SMSNotification(),
    AppNotification()
]

for notification in notifications:
    notification.send()