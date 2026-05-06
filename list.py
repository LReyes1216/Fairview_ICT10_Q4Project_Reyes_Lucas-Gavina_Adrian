from pyscript import document, display

class Classmate: #class name (Classmate)
    
    #Initiation
    def __init__(self, name, section, favsubject):
        self.name = name #Attribute
        self.section = section #Attribute
        self.favsubject = favsubject #Attribute
    
    #This allows for the creation of all introduction messages
    def introduce(self):
        return f"Hi! I am {self.name} from section {self.section}. My favorite subject is {self.favsubject}."

 
#Instantiate an object      
classmate1 = Classmate("Jairo", "Emerald", "Physical Education") 
classmate2 = Classmate("Shia", "Emerald", "Social Studies")
classmate3 = Classmate("Gavin", "Emerald", "TLE")
classmate4 = Classmate("Adrian", "Emerald", "Filipino")
classmate5 = Classmate("Joel", "Emerald", "Physical Education")

#For easy display, I compiled them in a list so they may be used in a loop
classmates = [classmate1, classmate2, classmate3, classmate4, classmate5]

#This will show the introduction messages
def show_list(e):
    #This is to reset the output field
    document.getElementById('output').innerHTML = ""
    for i in classmates:
        #.introduce() was used to apply the attributes of the classmates to the introduction message
        display(i.introduce(), target="output")
        
def add_classmate(e):
    #These are used to get the values from the input fields
    user_name = document.getElementById("name").value
    user_section = document.getElementById("section").value
    user_favsubject = document.getElementById("favsubject").value
    
    #This is an error message in case there is missing or no input
    if user_name == "" or user_section == "" or user_favsubject == "":
        display("ERROR! Please check all input fields!", target="output", append=False)
        return
    
    #This object has the user inputs so it may be added to the student list
    user_student = Classmate(user_name, user_section, user_favsubject)
    
    #This adds the user input to the list
    classmates.append(user_student)
    
    #When everything is done correctly, this will display
    display("New classmate added successfully!", target="output", append=False)