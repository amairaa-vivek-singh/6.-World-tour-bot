#first we welcome them 
print("--------------------Welcome to Doctolib------------------\n")
print("------------Answer some questions to get your appointment---------\n")
#we ask if they need appointment
answer= input("Do you want an appointment ?(Yes/No)").strip().lower()

#the answer of the input given by the user 
appointment=""
#the "if" part

if answer == "yes":
    time= input("At what time ?(Morning/Evening)")
    if time == "morning":
      appointment="Your appointment is booked for morning  .Thank for using Doctolib ,Bye !"   
    elif  time == "evening":
        appointment="Your appointment is booked for evening .Thank for using Doctolib ,Bye !"
else: 
    appointment="Thank you for using Doctolib , there is no appointment booked"

print(appointment)
