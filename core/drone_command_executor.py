class DroneCommandExecutor:

    def __init__(self):

        self.altitude = 0

    def execute(self, command):

        if command == "DRONE_TAKEOFF":

            print("Drone TAKING OFF")

            self.altitude = 1

        elif command == "DRONE_LAND":

            print("Drone LANDING")

            self.altitude = 0

        elif command == "DRONE_FORWARD":

            print("Drone moving FORWARD")

        elif command == "DRONE_BACKWARD":

            print("Drone moving BACKWARD")

        elif command == "DRONE_LEFT":

            print("Drone moving LEFT")

        elif command == "DRONE_RIGHT":

            print("Drone moving RIGHT")

        elif command == "DRONE_UP":

            self.altitude += 1

            print(
                "Drone moving UP. Altitude:",
                self.altitude
            )

        elif command == "DRONE_DOWN":

            self.altitude -= 1

            print(
                "Drone moving DOWN. Altitude:",
                self.altitude
            )

        elif command == "DRONE_STOP":

            print("Drone STOPPED")

        else:

            print("Unknown Drone Command")