from pyscript import document, display

def verify(E):

    result = document.getElementById("output")
    result.innerHTML = output

    fullname = document.getElementById("fname").value.strip()
    username = document.getElementById("user").value.strip()
    password = document.getElementById("pass").value.strip()
    output = document.getElementById("output")


    # Check if fields are empty
    if fullname == "" or username == "" or password == "":
        output.innerHTML = "Error: All fields are required."
        return
    elif fullname != fullname.title():
        output.innerHTML = "Error: Full Name must use Proper Capitalization (Title Case)."
        return
    elif len(username) <= 7:
        output.innerHTML = "Error: Not enough characters"
        return
    elif len(password) <= 9:
        output.innerHTML = "Error: Not enough characters"
        return
    else:
        output.innerHTML = "Welcome to Intrams!"