import json
import threading
import unittest
import urllib.request
from contextlib import redirect_stdout
from io import StringIO

from catalog import DOMAINS, TOPICS, by_id, groups, topics, validate_catalog
from runManually import main
from runManuallyUi import catalog_payload, create_server


class CodingInterviewAcademyTests(unittest.TestCase):
    def test_catalog_has_complete_java_and_python_tracks(self) -> None:
        validate_catalog()
        self.assertEqual(len(TOPICS), 100)
        self.assertEqual({topic.domain: len(topics(topic.domain)) for topic in TOPICS}, {
            "Java": 50,
            "Python": 50,
        })
        self.assertEqual(set(DOMAINS), {"Java", "Python"})

    def test_ids_are_unique_and_stable(self) -> None:
        ids = [topic.topic_id for topic in TOPICS]
        self.assertEqual(len(ids), len(set(ids)))
        for topic_id in ids:
            self.assertEqual(by_id(topic_id).topic_id, topic_id)
            self.assertRegex(topic_id, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

    def test_requested_groups_exist_in_both_domains(self) -> None:
        for domain in DOMAINS:
            self.assertIn("Arrays and Hashing", groups(domain))
            self.assertIn("Strings", groups(domain))
            self.assertIn("Two Pointers and Sliding Window", groups(domain))
        self.assertIn("Spring and Spring Boot", groups("Java"))
        self.assertIn("Hibernate and Persistence", groups("Java"))
        self.assertIn("Django, ORM, and Data", groups("Python"))
        self.assertIn("Asyncio and Web Frameworks", groups("Python"))

    def test_every_topic_has_verbal_coding_and_follow_up_content(self) -> None:
        for topic in TOPICS:
            self.assertTrue(topic.question)
            self.assertTrue(topic.verbal_answer)
            self.assertGreaterEqual(len(topic.approach), 3)
            self.assertTrue(topic.code)
            self.assertTrue(topic.complexity)
            self.assertGreaterEqual(len(topic.pitfalls), 3)
            self.assertGreaterEqual(len(topic.follow_ups), 3)

    def test_python_examples_compile(self) -> None:
        for topic in TOPICS:
            if topic.language == "python":
                compile(topic.code, f"<{topic.topic_id}>", "exec")

    def test_terminal_list_and_topic_are_noninteractive(self) -> None:
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(["--list"]), 0)
        self.assertIn("100 topics", output.getvalue())
        self.assertIn("java-two-sum", output.getvalue())
        detail = StringIO()
        with redirect_stdout(detail):
            self.assertEqual(main(["--topic", "java-two-sum"]), 0)
        self.assertIn("How to answer verbally:", detail.getvalue())
        self.assertIn("Follow-up questions:", detail.getvalue())

    def test_cli_rejects_invalid_actions(self) -> None:
        self.assertEqual(main(["--topic", "missing"]), 2)
        self.assertEqual(main(["--copy"]), 2)
        self.assertEqual(main(["--domain", "Java", "--topic", "python-two-sum"]), 2)

    def test_browser_catalog_is_complete(self) -> None:
        payload = catalog_payload()
        rendered = [
            topic
            for domain in payload["domains"]
            for group in domain["groups"]
            for topic in group["topics"]
        ]
        self.assertEqual(len(rendered), 100)
        self.assertEqual({item["domain"] for item in rendered}, {"Java", "Python"})

    def test_browser_http_endpoints_and_quit(self) -> None:
        server = create_server()
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        host, port = server.server_address[:2]
        base = f"http://{host}:{port}"
        try:
            with urllib.request.urlopen(base + "/", timeout=5) as response:
                page = response.read().decode()
                self.assertIn("Coding Interview Academy", page)
                self.assertIn("Latest Updates", page)
                self.assertIn("/api/latest", page)
            with urllib.request.urlopen(base + "/api/catalog", timeout=5) as response:
                payload = json.loads(response.read())
                count = sum(
                    len(group["topics"])
                    for domain in payload["domains"]
                    for group in domain["groups"]
                )
                self.assertEqual(count, 100)
            request = urllib.request.Request(base + "/quit", method="POST")
            with urllib.request.urlopen(request, timeout=5) as response:
                self.assertEqual(json.loads(response.read())["status"], "stopping")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == "__main__":
    unittest.main()
