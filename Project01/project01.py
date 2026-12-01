class Incident:
    def __init__(self, incident_id: int, name: str, incident_type: str, location: str, description):
        self.incident_id = incident_id
        self.name = name
        self.incident_type = incident_type
        self.location = location
        self.description = description

    def create_incident(self):
        pass

    def view_all_incidents(self):
        pass

    def search_incidents(self):
        pass

    def display_total_incidents(self):
        pass

    def exit_program(self):
        pass