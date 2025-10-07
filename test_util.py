# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import unittest
from unittest.mock import patch, MagicMock

import google.auth
from util import get_project_id


class TestUtil(unittest.TestCase):

    @patch.dict(os.environ, {"PROJECT_ID": "test-project-env"})
    def test_get_project_id_from_env(self):
        """
        Tests that the project ID is correctly retrieved from the
        environment variable.
        """
        self.assertEqual(get_project_id(), "test-project-env")

    @patch('google.auth.default', return_value=(None, 'test-project-auth'))
    def test_get_project_id_from_auth(self, mock_auth):
        """
        Tests that the project ID is correctly retrieved from google-auth
        when the environment variable is not set.
        """
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(get_project_id(), "test-project-auth")

if __name__ == '__main__':
    unittest.main()