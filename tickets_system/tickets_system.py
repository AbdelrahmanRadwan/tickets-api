from tickets_system.ticket import Ticket


class TicketsSystem:
    def __init__(self):
        self.tickets = {}

    def get_ticket(self, ticket_id):
        if ticket_id is not None:
            ticket = self.tickets.get(str(ticket_id))
            return [ticket.to_json()] if ticket else []
        return [ticket.to_json() for ticket in self.tickets.values()]

    def add_ticket(self):
        new_ticket = Ticket()
        self.tickets[str(new_ticket.id)] = new_ticket
        return new_ticket.to_json()

    def validate_ticket(self, ticket_id):
        if ticket_id and str(ticket_id) in self.tickets:
            self.tickets[str(ticket_id)].valid = True
            return self.tickets[str(ticket_id)].to_json()
        return {}

    def invalidate_ticket(self, ticket_id):
        if ticket_id and str(ticket_id) in self.tickets:
            self.tickets[str(ticket_id)].valid = False
            return self.tickets[str(ticket_id)].to_json()
        return {}
