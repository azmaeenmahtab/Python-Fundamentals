import io
import os
import tempfile
import unittest
from unittest.mock import patch

import day_06


class TestSupportTicketSystem(unittest.TestCase):
    def setUp(self):
        self.original_dir = os.getcwd()
        self.temp_dir = tempfile.TemporaryDirectory()
        os.chdir(self.temp_dir.name)

    def tearDown(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()

    def test_detect_category(self):
        self.assertEqual(day_06.detect_category("My payment failed"), "Payment")
        self.assertEqual(day_06.detect_category("Cannot login to account"), "Account")
        self.assertEqual(day_06.detect_category("Found a bug in the app"), "Technical")
        self.assertEqual(day_06.detect_category("My delivery is late"), "Delivery")
        self.assertEqual(day_06.detect_category("General question"), "General")

    def test_detect_priority(self):
        self.assertEqual(day_06.detect_priority("This is urgent"), "High")
        self.assertEqual(day_06.detect_priority("I have a problem"), "Medium")
        self.assertEqual(day_06.detect_priority("Just checking hours"), "Low")

    def test_generate_ticket_id(self):
        ticket_id = day_06.generate_ticket_id()
        self.assertTrue(ticket_id.startswith("TKT-"))

    def test_load_and_save_tickets(self):
        self.assertEqual(day_06.load_tickets(), [])

        sample = [{"ticket_id": "TKT-1001", "customer_name": "Rahim"}]
        day_06.save_tickets(sample)
        self.assertEqual(day_06.load_tickets(), sample)

    def test_create_ticket_validation(self):
        inputs = [
            "123",
            "Azmaeen",
            "user@yahoo.com",
            "Azmaeen@GMAIL.com",
            "3",
            "My payment failed urgently"
        ]
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new=io.StringIO()):
            day_06.create_ticket()

        tickets = day_06.load_tickets()
        self.assertEqual(len(tickets), 1)
        self.assertEqual(tickets[0]["customer_name"], "Azmaeen")
        self.assertEqual(tickets[0]["email"], "azmaeen@gmail.com")
        self.assertEqual(tickets[0]["category"], "Payment")
        self.assertEqual(tickets[0]["priority"], "High")
        self.assertEqual(tickets[0]["status"], "Open")

    def test_search_ticket(self):
        day_06.save_tickets([
            {
                "ticket_id": "TKT-1001",
                "customer_name": "Rakib",
                "email": "rakib@gmail.com",
                "description": "Transaction problem",
                "category": "Payment",
                "priority": "Medium",
                "status": "Open",
                "created_at": "2026-12-01 10:00:00"
            }
        ])

        found_output = io.StringIO()
        with patch("builtins.input", return_value="TKT-1001"), patch("sys.stdout", new=found_output):
            day_06.search_ticket()
        self.assertIn("Rakib", found_output.getvalue())

        missing_output = io.StringIO()
        with patch("builtins.input", return_value="TKT-9999"), patch("sys.stdout", new=missing_output):
            day_06.search_ticket()
        self.assertIn("No ticket found", missing_output.getvalue())

    def test_filter_tickets(self):
        day_06.save_tickets([
            {
                "ticket_id": "TKT-1",
                "customer_name": "A",
                "email": "a@gmail.com",
                "description": "Payment issue",
                "category": "Payment",
                "priority": "High",
                "status": "Open",
                "created_at": "2026-12-01 10:00:00"
            },
            {
                "ticket_id": "TKT-2",
                "customer_name": "B",
                "email": "b@gmail.com",
                "description": "Delivery late",
                "category": "Delivery",
                "priority": "Low",
                "status": "Closed",
                "created_at": "2026-12-01 10:05:00"
            }
        ])

        output = io.StringIO()
        with patch("builtins.input", side_effect=["Payment", "", ""]), patch("sys.stdout", new=output):
            day_06.filter_tickets()
        self.assertIn("TKT-1", output.getvalue())
        self.assertNotIn("TKT-2", output.getvalue())

    def test_update_ticket_status(self):
        day_06.save_tickets([
            {
                "ticket_id": "TKT-1",
                "customer_name": "A",
                "email": "a@gmail.com",
                "description": "Login issue",
                "category": "Account",
                "priority": "Medium",
                "status": "Open",
                "created_at": "2026-12-01 10:00:00"
            }
        ])

        with patch("builtins.input", return_value="invalid"), patch("sys.stdout", new=io.StringIO()):
            day_06.update_ticket_status("TKT-1")
        self.assertEqual(day_06.load_tickets()[0]["status"], "Open")

        with patch("builtins.input", return_value="Closed"), patch("sys.stdout", new=io.StringIO()):
            day_06.update_ticket_status("TKT-1")
        self.assertEqual(day_06.load_tickets()[0]["status"], "Closed")

    def test_delete_ticket(self):
        day_06.save_tickets([
            {
                "ticket_id": "TKT-1",
                "customer_name": "A",
                "email": "a@gmail.com",
                "description": "Login issue",
                "category": "Account",
                "priority": "Medium",
                "status": "Open",
                "created_at": "2026-12-01 10:00:00"
            }
        ])

        with patch("sys.stdout", new=io.StringIO()):
            day_06.delete_ticket("TKT-1")
        self.assertEqual(day_06.load_tickets(), [])

    def test_show_statistics(self):
        day_06.save_tickets([
            {"ticket_id": "TKT-1", "category": "Payment", "priority": "High", "status": "Open"},
            {"ticket_id": "TKT-2", "category": "Account", "priority": "Low", "status": "Closed"}
        ])

        output = io.StringIO()
        with patch("sys.stdout", new=output):
            day_06.show_statistics()
        text = output.getvalue()
        self.assertIn("Total Tickets: 2", text)
        self.assertIn("Open Tickets: 1", text)
        self.assertIn("Resolved Tickets: 1", text)
        self.assertIn("High Priority Tickets: 1", text)


if __name__ == "__main__":
    unittest.main()
