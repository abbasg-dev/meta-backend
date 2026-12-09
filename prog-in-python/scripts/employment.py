# Parent classes vs. child classes
class Employees:
  def __init__(self, name, last) -> None:
    self.name = name
    self.last = last

class Supervisors(Employees):
  def __init__(self, name, last, password) -> None:
    super().__init__(name, last)
    self.password = password

class Chefs(Employees):
  def leave_request(self, days):
    return "May I take a leave for " + str(days) + " days"

abbas = Supervisors("Abbas", "A", "apple")

emily = Chefs("Emily", "E")
jad = Chefs("Jad", "J")

print(emily.leave_request(3))
print(abbas.password)
print(emily.name)
