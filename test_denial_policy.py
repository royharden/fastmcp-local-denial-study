"""Exercise fixed synthetic denial cases without external services."""

import unittest

from denial_policy import missing_required_scopes


class DenialPolicyTests(unittest.TestCase):
    def test_empty_grants_leave_the_required_scope_missing(self):
        self.assertEqual(
            missing_required_scopes(frozenset({"notes:read"}), frozenset()),
            frozenset({"notes:read"}),
        )

    def test_unrelated_grants_leave_the_required_scope_missing(self):
        self.assertEqual(
            missing_required_scopes(
                frozenset({"notes:read"}), frozenset({"calendar:read"})
            ),
            frozenset({"notes:read"}),
        )

    def test_partial_grants_identify_only_the_missing_scope(self):
        self.assertEqual(
            missing_required_scopes(
                frozenset({"notes:read", "notes:write"}), frozenset({"notes:read"})
            ),
            frozenset({"notes:write"}),
        )
