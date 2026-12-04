class Incident:
    def __init__(self, incident_id: int, name: str, incident_type: str, location: str, description: str) -> None:
        self.incident_id = incident_id
        self.name = name
        self.incident_type = incident_type
        self.location = location
        self.description = description

    def create_incident(self) -> list[int | str]:
        self.incident_id: int = int(input("Generate a number for this incident: "))
        self.name: str = input("Enter the officer's name: ")
        self.incident_type: str = input("What type was this incident? ")
        self.location: str = input("Where did this incident occur? ")
        self.description: str = input("Enter a brief description of the incident: ")

        creation_list: list[int | str] = [self.incident_id, self.name, self.incident_type, self.location, self.description]

        return creation_list

    def view_all_incidents(self):
        pass

    def search_incidents(self):
        pass

    def display_total_incidents(self):
        pass

    def exit_program(self):
        pass

incident_instances: list[Incident] = [] #This is an empty list that will store all the instances of the class

while True:
    occurrence: str = input("Did an incident occur? Yes/No")
    occurrence.lower()

    if occurrence == 'yes':
        Incident.create_incident()

    if occurrence == 'no':
        break
