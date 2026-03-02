from pyscript import document, display

def signup(E):

    result = document.getElementById("output")
    result.innerHTML = ""

    fullname = document.getElementById("fname").value.strip()
    username = document.getElementById("user").value.strip()
    password = document.getElementById("pass").value.strip()
    # output = document.getElementById("output")


    # Check if fields are empty
    if fullname == "" or username == "" or password == "":

        display("error, all fields are required", target="output")
        # result.innerHTML = "Error: All fields are required."
        # return
    elif fullname != fullname.title():

        display("needs proper capitalization", target="output")
        # result.innerHTML = "Error: Full Name must use Proper Capitalization (Title Case)."
        # return
    elif len(username) <= 6:

        display("needs 7 or more characters", target="output")
        # result.innerHTML = "Error: Not enough characters"
        # return
    elif len(password) <= 9:

        display("needs 10 or more characters", target="output")
        # result.innerHTML = "Error: Not enough characters"
        # return
    else:
        display("welcome to intrams!", target="output")
        # result.innerHTML = "Welcome to Intrams!"
