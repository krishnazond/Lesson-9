units=int(input("please enter number of units you consumed"))

if(units<50):
    amount=units*2.60
    surcharge=25

elif(units<=100):
    amount=130+((units-50)*3.25)
    sucharge=35

elif(units<=200):
    amount=130+162.5+((units-100)*8.45)
    sucharge=45

else:
    amount=130+162.5+526+((units-200)*8.45)
    sucharge=75
total=amount+sucharge    
print("\nElectricity Bill=%.2f" %total)                