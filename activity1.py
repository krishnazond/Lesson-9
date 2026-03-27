medical_cause=input("do you have a medical cause").strip().upper()

if medical_cause=="Y":
    print("student is allowed to take the exam")

else:
    atten=float(input("what is your attendance percentage"))

    if atten>=75:
     print("allowed")

    else:
     print("not allowed")     
