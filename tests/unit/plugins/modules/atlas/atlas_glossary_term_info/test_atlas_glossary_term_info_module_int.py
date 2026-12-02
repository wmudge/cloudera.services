# -*- coding: utf-8 -*-

# Copyright 2026 Cloudera, Inc. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import os
from typing import Optional

import pytest

from ansible_collections.cloudera.services.plugins.modules import (
    atlas_glossary_term_info,
)
from ansible_collections.cloudera.services.tests.unit import (
    AnsibleExitJson,
    AnsibleFailJson,
)

REQUIRED_ENV_VARS = [
    "ATLAS_API_URL",
    "ATLAS_API_USERNAME",
    "ATLAS_API_PASSWORD",
]

UNKNOWN_GUID = "00000000-0000-0000-0000-000000000000"


@pytest.fixture
def atlas_module_args(module_args, env_context):
    """Fixture to set common module args for Atlas tests."""

    def _atlas_module_args(overrides: Optional[dict] = None) -> None:
        overrides = overrides or {}
        args = {
            "url": env_context["ATLAS_API_URL"],
            "url_username": env_context["ATLAS_API_USERNAME"],
            "url_password": env_context["ATLAS_API_PASSWORD"],
            "force_basic_auth": True,
            "validate_certs": os.environ.get("ATLAS_VALIDATE_CERTS", "false").lower()
            == "true",
        }
        if overrides:
            args.update(overrides)
        module_args(args)

    return _atlas_module_args


def test_atlas_glossary_term_info_module_by_guid(
    atlas_module_args,
    atlas_glossary_term_set,
):
    """Test a guid alone returns the term with its glossary, category and synonym."""
    glossary, category, account, loan = atlas_glossary_term_set
    atlas_module_args({"guid": loan.guid})

    with pytest.raises(AnsibleExitJson) as e:
        atlas_glossary_term_info.main()

    assert e.value["changed"] is False
    assert len(e.value["terms"]) == 1
    term = e.value["terms"][0]
    assert term["guid"] == loan.guid
    assert term["name"] == "Loan"
    assert term["anchor"]["glossary_guid"] == glossary.guid
    assert [t["term_guid"] for t in term["synonyms"]] == [account.guid]


def test_atlas_glossary_term_info_module_by_glossary_and_name(
    atlas_module_args,
    atlas_glossary_term_set,
):
    """Test a glossary name and a term name find the term and its category."""
    glossary, category, account, _ = atlas_glossary_term_set
    atlas_module_args({"glossary": glossary.name, "name": "Account"})

    with pytest.raises(AnsibleExitJson) as e:
        atlas_glossary_term_info.main()

    assert [t["guid"] for t in e.value["terms"]] == [account.guid]
    assert [c["category_guid"] for c in e.value["terms"][0]["categories"]] == [
        category.guid,
    ]


def test_atlas_glossary_term_info_module_by_glossary_qualified_name(
    atlas_module_args,
    atlas_glossary_term_set,
):
    """Test a glossary qualified name and a term name find the term."""
    glossary, _, _, loan = atlas_glossary_term_set
    atlas_module_args(
        {"glossary_qualified_name": glossary.qualified_name, "name": "Loan"},
    )

    with pytest.raises(AnsibleExitJson) as e:
        atlas_glossary_term_info.main()

    assert [t["guid"] for t in e.value["terms"]] == [loan.guid]


def test_atlas_glossary_term_info_module_lists_a_whole_glossary(
    atlas_module_args,
    atlas_glossary_term_set,
):
    """Test a glossary without a term name returns all of its terms."""
    glossary, _, account, loan = atlas_glossary_term_set
    atlas_module_args({"glossary_guid": glossary.guid})

    with pytest.raises(AnsibleExitJson) as e:
        atlas_glossary_term_info.main()

    assert sorted(t["guid"] for t in e.value["terms"]) == sorted(
        [account.guid, loan.guid],
    )


def test_atlas_glossary_term_info_module_unknown_term_returns_no_terms(
    atlas_module_args,
    atlas_glossary_term_set,
):
    """Test a term name nothing carries returns an empty list."""
    glossary, _, _, _ = atlas_glossary_term_set
    atlas_module_args({"glossary": glossary.name, "name": "Nope"})

    with pytest.raises(AnsibleExitJson) as e:
        atlas_glossary_term_info.main()

    assert e.value["terms"] == []


def test_atlas_glossary_term_info_module_unknown_guid_returns_no_terms(
    atlas_module_args,
):
    """Test a guid nothing carries returns an empty list."""
    atlas_module_args({"guid": UNKNOWN_GUID})

    with pytest.raises(AnsibleExitJson) as e:
        atlas_glossary_term_info.main()

    assert e.value["terms"] == []


def test_atlas_glossary_term_info_module_unknown_glossary_fails(
    atlas_module_args,
    atlas_glossary_name,
):
    """Test a glossary that does not exist fails the task."""
    atlas_module_args({"glossary": atlas_glossary_name, "name": "Account"})

    with pytest.raises(AnsibleFailJson) as e:
        atlas_glossary_term_info.main()

    assert atlas_glossary_name in e.value["msg"]
