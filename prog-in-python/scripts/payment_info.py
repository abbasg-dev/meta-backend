# Instance methods
class Payslips:
  def __init__(self, name, payment, amount) -> None:
    self.name = name
    self.payment = payment
    self.amount = amount

  def pay(self):
    self.payment = "yes"

  def status(self):
    if self.payment == "yes":
      return self.name + " is paid " + str(self.amount)
    else:
      return self.name + " is not paid yet"

abbas = Payslips("Abbas", "no", 1000)
mike = Payslips("Mike", "no", 3000)

print(abbas.status(), "\n",mike.status())

abbas.pay()
print("After payment")
print(abbas.status(), "\n", mike.status())
