import json
from unittest import TestCase
from tickets_system.tickets_system import TicketsSystem


class TestTicketsSystem(TestCase):

    def test_add_validate_invalidate_tickets(self):
        tickets_system = TicketsSystem()
        # Try to add a ticket and check if it is added or not
        added_ticket = tickets_system.add_ticket()
        ticked_id = str(added_ticket["id"])
        self.assertIsInstance(added_ticket["id"], str)
        self.assertEqual(str(tickets_system.tickets[ticked_id].id), ticked_id)
        # validate the added ticket
        self.assertEqual(tickets_system.validate_ticket(ticked_id)["valid"], True)
        # invalidate the ticket and check again
        self.assertEqual(tickets_system.invalidate_ticket(ticked_id)["valid"], False)
        # ensure serialized ticket is directly JSON-serializable
        self.assertEqual(json.loads(json.dumps(added_ticket))["id"], ticked_id)

    def test_add_tickets_get_tickets(self):
        tickets_system = TicketsSystem()
        for i in range(5):
            tickets_system.add_ticket()
        self.assertEqual(len(tickets_system.get_ticket(None)), 5)

    def test_get_ticket_by_id(self):
        tickets_system = TicketsSystem()
        first = tickets_system.add_ticket()
        tickets_system.add_ticket()
        result = tickets_system.get_ticket(first["id"])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["id"], first["id"])

    def test_get_ticket_unknown_id_returns_empty_list(self):
        tickets_system = TicketsSystem()
        tickets_system.add_ticket()
        self.assertEqual(tickets_system.get_ticket("does-not-exist"), [])
        self.assertEqual(tickets_system.get_ticket(""), [])

    def test_validate_invalidate_unknown_id_returns_empty_dict(self):
        tickets_system = TicketsSystem()
        self.assertEqual(tickets_system.validate_ticket("does-not-exist"), {})
        self.assertEqual(tickets_system.invalidate_ticket("does-not-exist"), {})
        self.assertEqual(tickets_system.validate_ticket(None), {})
        self.assertEqual(tickets_system.invalidate_ticket(None), {})
