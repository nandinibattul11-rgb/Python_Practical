#Q2 Hospital Patient Management System 
import threading
#Creating a Class Patient
class Patient:
    def __init__(self, patient_id, patient_name, disease_name):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.disease_name = disease_name
#Handling the Exceptions
        try:
            if not self.patient_id.isdigit():
                raise ValueError("Patient ID Should be Numeric")
            elif self.patient_name == "":
                raise ValueError("Patient Name Cannot be Empty")
            elif self.disease_name == "":
                raise ValueError("Disease Name Cannot be Empty")

        except ValueError as e:
            print("Error:", e)
            raise

        else:
            print("Patient Registered Successfully")

        finally:
            print("Registration Process Completed")

    def registration(self):
        print("\n--- Patient Registration ---")
        print("Patient ID:", self.patient_id)
        print("Patient Name:", self.patient_name)
        print("Disease Name:", self.disease_name)
#Consultation class
    def consultation(self):
        print("\n--- Patient Consultation ---")
        print("Patient Name:", self.patient_name)
        print("Consultation in Progress")
        print("Consultation Completed")

#Patient Details
try:
    patient_id = input("Enter Patient ID: ")
    patient_name = input("Enter Patient Name: ")
    disease_name = input("Enter Disease Name: ")

    p1 = Patient(patient_id, patient_name, disease_name)
#Creating 2 threads
    t1 = threading.Thread(target=p1.registration)
    t2 = threading.Thread(target=p1.consultation)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Invalid Patient Details:", e)