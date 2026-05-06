from pyscript import document, display

#These are all the functions that will be called when the "Reveal" buttons are clicked. Each function corresponds to a specific photo and caption.
def add_photo1(e):
    document.getElementById("emerald1").src = ""
    document.getElementById("output1").innerHTML = ""
    
    #When the button is clicked, the image source will change from empty.png to emerald1.png, revealing the photo.
    document.getElementById("emerald1").src = "emerald1.png"
    display("Class Shenanigans!", target="output1", append=False) #This will display the caption for the photo.

#The action in the following functions is the same as add_photo1, but with different image sources and output fields.
def add_photo2(e):
    document.getElementById("emerald2").src = ""
    document.getElementById("output2").innerHTML = ""
    
    document.getElementById("emerald2").src = "emerald2.png"
    display("Intrams Red Bulldogs!", target="output2", append=False)

def add_photo3(e):
    document.getElementById("emerald3").src = ""
    document.getElementById("output3").innerHTML = ""
    
    document.getElementById("emerald3").src = "emerald3.png"
    display("Spuds!", target="output3", append=False)

def add_photo4(e):
    document.getElementById("emerald4").src = ""
    document.getElementById("output4").innerHTML = ""
    
    document.getElementById("emerald4").src = "emerald4.png"
    display("JCO 2026!", target="output4", append=False)

def add_photo5(e):
    document.getElementById("emerald5").src = ""
    document.getElementById("output5").innerHTML = ""
    
    document.getElementById("emerald5").src = "emerald5.png"
    display("Intrams pt. 2!", target="output5", append=False)

def add_photo6(e):
    document.getElementById("emerald6").src = ""
    document.getElementById("output6").innerHTML = ""
    
    document.getElementById("emerald6").src = "emerald6.png"
    display("Peace Congress!", target="output6", append=False)

def add_photo7(e):
    document.getElementById("emerald7").src = ""
    document.getElementById("output7").innerHTML = ""
    
    document.getElementById("emerald7").src = "emerald7.png"
    display("Pasig Clean-up!", target="output7", append=False)

def add_photo8(e):
    document.getElementById("emerald8").src = ""
    document.getElementById("output8").innerHTML = ""
    
    document.getElementById("emerald8").src = "emerald8.png"
    display("Food Fair!", target="output8", append=False)