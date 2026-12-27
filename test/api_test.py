from unittest import TestCase
import main as api


class TestTicketsApi(TestCase):

    def setUp(self):
        api.tickets_system.tickets.clear()
        self.client = api.app.test_client()

    def test_heartbeat(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {})

    def test_create_get_invalidate_validate_ticket(self):
        create_resp = self.client.post('/ticket')
        self.assertEqual(create_resp.status_code, 201)
        ticket = create_resp.get_json()
        self.assertTrue(ticket['valid'])

        get_resp = self.client.get('/ticket', query_string={'id': ticket['id']})
        self.assertEqual(get_resp.status_code, 200)
        self.assertEqual(len(get_resp.get_json()), 1)
        self.assertEqual(get_resp.get_json()[0]['id'], ticket['id'])

        all_resp = self.client.get('/ticket')
        self.assertEqual(all_resp.status_code, 200)
        self.assertEqual(len(all_resp.get_json()), 1)

        inv_resp = self.client.put('/ticket/invalidate', query_string={'id': ticket['id']})
        self.assertEqual(inv_resp.status_code, 200)
        self.assertFalse(inv_resp.get_json()['valid'])

        val_resp = self.client.put('/ticket/validate', query_string={'id': ticket['id']})
        self.assertEqual(val_resp.status_code, 200)
        self.assertTrue(val_resp.get_json()['valid'])

    def test_unknown_ticket_returns_404(self):
        self.client.post('/ticket')

        get_resp = self.client.get('/ticket', query_string={'id': 'missing-id'})
        self.assertEqual(get_resp.status_code, 404)
        self.assertEqual(get_resp.get_json(), [])

        inv_resp = self.client.put('/ticket/invalidate', query_string={'id': 'missing-id'})
        self.assertEqual(inv_resp.status_code, 404)
        self.assertEqual(inv_resp.get_json(), {})

        val_resp = self.client.put('/ticket/validate', query_string={'id': 'missing-id'})
        self.assertEqual(val_resp.status_code, 404)
        self.assertEqual(val_resp.get_json(), {})

    def test_non_standard_update_method_rejected(self):
        resp = self.client.open('/ticket/invalidate', method='UPDATE')
        self.assertEqual(resp.status_code, 405)
