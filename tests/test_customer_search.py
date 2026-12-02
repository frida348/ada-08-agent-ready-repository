import unittest

from src.customer_search import search_names


class CustomerSearchTests(unittest.TestCase):
    def test_empty_or_whitespace_only_query_returns_no_matches(self):
        for query in ("", " ", "\t\n"):
            with self.subTest(query=query):
                self.assertEqual(search_names(["Ana Maria", query], query), [])

    def test_trims_query_edges_and_preserves_literal_substring_matching(self):
        self.assertEqual(
            search_names(["Ana B. Cruz", "Ana BC Cruz", "Jo B. Cruz"], "\t b. c \n"),
            ["Ana B. Cruz", "Jo B. Cruz"],
        )

    def test_matches_substrings_case_insensitively_in_input_order(self):
        self.assertEqual(
            search_names(["Ramona", "Luis", "Monica"], "MON"),
            ["Ramona", "Monica"],
        )


if __name__ == "__main__":
    unittest.main()
