class Incident:
    def __init__(self) -> None:
        pass

    def create_incident(self) -> list[int | str]:
        incident_id: int = int(input("Generate a number for this incident: "))
        name: str = input("Enter the officer's name: ")
        incident_type: str = input("What type was this incident? ")
        location: str = input("Where did this incident occur? ")
        description: str = input("Enter a brief description of the incident: ")

        incident: list[int | str] = [incident_id, name, incident_type, location, description]

        return incident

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
        incident: Incident = Incident()
        incident.create_incident()

        incident_instances.append(incident)

    if occurrence == 'no':
        break