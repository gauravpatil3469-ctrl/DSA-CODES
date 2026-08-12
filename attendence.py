class AttendanceList:
    def __init__(self):
        self.head = None

    # Insert attendance at the end
    def insert_attendance(self, day, status):
        status = status.capitalize()

        if status not in ["Present", "Absent"]:
            print("Invalid status! Enter Present or Absent.")
            return

        new_node = Node(day, status)

        # If list is empty
        if self.head is None:
            self.head = new_node
            return

        # Traverse to the last node
        temp = self.head
        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    # Update attendance for a given day
    def update_attendance(self, day, new_status):
        new_status = new_status.capitalize()

        if new_status not in ["Present", "Absent"]:
            print("Invalid status! Enter Present or Absent.")
            return

        temp = self.head

        while temp is not None:
            if temp.day == day:
                temp.status = new_status
                print("Attendance updated successfully.")
                return
            temp = temp.next

        print("Day not found.")

    # Calculate total present and absent days
    def calculate_total(self):
        present = 0
        absent = 0

        temp = self.head

        while temp is not None:
            if temp.status == "Present":
                present += 1
            else:
                absent += 1

            temp = temp.next

        return present, absent
    # Display attendance list
    def display(self):
        if self.head is None:
            print("Attendance list is empty.")
            return

        print("\nAttendance List")
        print("----------------------")

        temp = self.head

        while temp is not None:
            print("Day:", temp.day, "| Status:", temp.status)
            temp = temp.next

        present, absent = self.calculate_total()

        print("----------------------")
        print("Total Present:", present)
        print("Total Absent :", absent)


# Main Program
attendance = AttendanceList()

while True:
    print("\n===== Student Attendance System =====")
    print("1. Insert Attendance")
    print("2. Update Attendance")
    print("3. Calculate Total Attendance")
    print("4. Display Attendance")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        day = int(input("Enter day number: "))
        status = input("Enter attendance (Present/Absent): ")
        attendance.insert_attendance(day, status)
        print("Attendance inserted successfully.")

    elif choice == 2:
        day = int(input("Enter day to update: "))
        status = input("Enter new attendance (Present/Absent): ")
        attendance.update_attendance(day, status)

    elif choice == 3:
        present, absent = attendance.calculate_total()
        print("Total Present Days:", present)
        print("Total Absent Days :", absent)

    elif choice == 4:
        attendance.display()

    elif choice == 5:
        print("Program ended.")
        break

    else:
        print("Invalid choice!")
