# Decorator
def format_report(func):
    def wrapper(self):
        print("----- REPORT START -----")
        func(self)
        print("----- REPORT END -----")
    return wrapper


class Report:

    count = 0

    def __init__(self, title, content):
        self.title = title
        self.content = content
        Report.count += 1

    @classmethod
    def total_reports(cls):
        print("Total Reports:", cls.count)

    @format_report
    def display(self):
        print("Title:", self.title)
        print("Content:", self.content)

    def __str__(self):
        return self.title


# Main Program

r1 = Report("Student Report", "Python Performance")
r2 = Report("Sales Report", "Monthly Sales")

r1.display()
r2.display()

print("Report Name:", r1)

Report.total_reports()