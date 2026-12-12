
import json
from employee import details, employee_name, age, title

def create_dict(name, age, title):
  """Creates a dictionary that stores an employee's information."""
  return {
    "first_name": str(name),
    "age": int(age),
    "title": str(title)
  }

def write_json_to_file(json_obj, output_file):
  """Write JSON string to file."""
  newfile = open(output_file, "w")
  newfile.write(json_obj)
  newfile.close()

def main():
  # Print employee details
  details()

  # Create employee dictionary
  employee_dict = create_dict(employee_name, age, title)
  print("employee_dict: " + str(employee_dict))

  # Convert dictionary to JSON
  json_object = json.dumps(employee_dict)
  print("json_object: " + str(json_object))

  # Write JSON object to file
  write_json_to_file(json_object, "employee.json")

if __name__ == "__main__":
  main()
