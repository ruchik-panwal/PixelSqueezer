# main.py

# Import the Controller class from its new location
from controller.controller import Controller 

if __name__ == "__main__":
    # Create an instance of the Controller and start the application
    app = Controller()
    app.run_resizer()