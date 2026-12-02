#!/usr/bin/python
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

DOCUMENTATION = r"""
module: atlas_glossary_term_info
short_description: Retrieve glossary terms from Apache Atlas
description:
  - Retrieve one or more terms from an Apache Atlas glossary, each with its categories, its related terms, and the entities it is assigned to.
  - Identify a term by its GUID, which is unique across Atlas, or by its name within a glossary. Without a name, all terms of the glossary are returned.
  - Fails when the glossary does not exist. Returns no terms, and does not fail, when no term matches.
author:
  - "Webster Mudge (@wmudge)"
version_added: "1.2.0"
options:
  guid:
    description:
      - GUID of the term.
      - Mutually exclusive with O(name), O(glossary), O(glossary_qualified_name), and O(glossary_guid).
    type: str
  name:
    description:
      - Name of the term.
      - Requires one of O(glossary), O(glossary_qualified_name), or O(glossary_guid).
    type: str
  glossary:
    description:
      - Name of the glossary that holds the terms.
      - Fails if more than one glossary has this name; use O(glossary_guid) or O(glossary_qualified_name) instead.
      - Mutually exclusive with O(glossary_qualified_name) and O(glossary_guid).
    type: str
  glossary_qualified_name:
    description:
      - Qualified name of the glossary that holds the terms.
      - Mutually exclusive with O(glossary) and O(glossary_guid).
    type: str
  glossary_guid:
    description:
      - GUID of the glossary that holds the terms.
      - Mutually exclusive with O(glossary) and O(glossary_qualified_name).
    type: str
extends_documentation_fragment:
  - cloudera.services.services_client
attributes:
  check_mode:
    description:
      - This module supports check mode.
    support: full
seealso:
  - module: cloudera.services.atlas_glossary_info
  - module: cloudera.services.atlas_glossary_category_info
"""

EXAMPLES = r"""
# NOTE: Examples do not include connection and authentication fields
- name: Retrieve a term by name within a glossary
  cloudera.services.atlas_glossary_term_info:
    glossary: Banking
    name: Account
  register: account

- name: List all terms of a glossary by the glossary name
  cloudera.services.atlas_glossary_term_info:
    glossary: Banking

- name: Retrieve a term by GUID
  cloudera.services.atlas_glossary_term_info:
    guid: 5932c81e-0258-4bdc-a49f-8d3370e62f79

- name: List the entities a term is assigned to
  ansible.builtin.debug:
    msg: "{{ account.terms[0].assigned_entities | map(attribute='display_text') | list }}"
  when: account.terms | length > 0
"""

RETURN = r"""
terms:
  description:
    - The terms that match, as a list. Empty when nothing matches.
    - Top-level keys are snake_case; the names inside RV(terms[].additional_attributes) are exactly the names Atlas uses.
  type: list
  elements: dict
  returned: always
  contains:
    guid:
      description: Atlas-assigned identifier.
      type: str
    name:
      description: Name of the term.
      type: str
    qualified_name:
      description:
        - Qualified name of the term.
        - Atlas does not keep it current after a rename, so do not rely on it to find a term.
      type: str
    short_description:
      description: Short description of the term.
      type: str
    long_description:
      description: Long description of the term.
      type: str
    abbreviation:
      description: Abbreviation of the term.
      type: str
    usage:
      description: Usage notes of the term.
      type: str
    examples:
      description: Examples of the term.
      type: list
      elements: str
    additional_attributes:
      description: User-defined attributes, keyed by the names Atlas uses.
      type: dict
    anchor:
      description: The glossary that holds the term.
      type: dict
      contains:
        glossary_guid:
          description: GUID of the glossary.
          type: str
        relation_guid:
          description: GUID of the relationship that anchors the term to the glossary.
          type: str
        display_text:
          description: Name of the glossary.
          type: str
    categories:
      description: Headers of the categories the term is in.
      type: list
      elements: dict
      contains:
        category_guid:
          description: GUID of the category.
          type: str
        relation_guid:
          description: GUID of the relationship between the category and the term.
          type: str
        display_text:
          description: Name of the category.
          type: str
    assigned_entities:
      description: The entities the term is assigned to.
      type: list
      elements: dict
      contains:
        guid:
          description: GUID of the entity.
          type: str
        type_name:
          description: Type of the entity.
          type: str
        qualified_name:
          description: Qualified name of the entity.
          type: str
        display_text:
          description: Display name of the entity.
          type: str
        entity_status:
          description: Status of the entity.
          type: str
        relationship_type:
          description: Type of the assignment relationship.
          type: str
        relationship_guid:
          description: GUID of the assignment relationship.
          type: str
        relationship_status:
          description: Status of the assignment relationship, C(DELETED) once unassigned.
          type: str
    synonyms:
      description: Terms with the same meaning (symmetric).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    antonyms:
      description: Terms with the opposite meaning (symmetric).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    see_also:
      description: Related terms (symmetric).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    preferred_terms:
      description: Terms that are preferred over this one.
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    preferred_to_terms:
      description: Terms this one is preferred over (inverse of RV(terms[].preferred_terms)).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    replacement_terms:
      description: Terms that replace this one.
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    replaced_by:
      description: Terms this one replaces (inverse of RV(terms[].replacement_terms)).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    translation_terms:
      description: Translations of this term.
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    translated_terms:
      description: Terms this one is a translation of (inverse of RV(terms[].translation_terms)).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    is_a:
      description: Terms this one is a kind of.
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    classifies:
      description: Terms that are a kind of this one (inverse of RV(terms[].is_a)).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    valid_values:
      description: Terms that are valid values of this one.
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
    valid_values_for:
      description: Terms this one is a valid value of (inverse of RV(terms[].valid_values)).
      type: list
      elements: dict
      contains:
        term_guid:
          description: GUID of the related term.
          type: str
        relation_guid:
          description: GUID of the relationship.
          type: str
        display_text:
          description: Name of the related term.
          type: str
        description:
          description: Description of the relationship.
          type: str
        expression:
          description: Expression of the relationship.
          type: str
        steward:
          description: Steward of the relationship.
          type: str
        source:
          description: Source of the relationship.
          type: str
        status:
          description: Status of the relationship.
          type: str
"""

from typing import Any, Dict, List, Optional

from ansible_collections.cloudera.services.plugins.module_utils.common import (
    ServicesModule,
    to_dict,
)
from ansible_collections.cloudera.services.plugins.module_utils.atlas_glossary import (
    AtlasGlossaryTerm,
    AtlasGlossaryClient,
    resolve_glossary,
)


class AtlasGlossaryTermInfoModule(ServicesModule):
    def __init__(self):
        super().__init__(
            argument_spec=dict(
                guid=dict(type="str", required=False),
                name=dict(type="str", required=False),
                glossary=dict(type="str", required=False),
                glossary_qualified_name=dict(type="str", required=False),
                glossary_guid=dict(type="str", required=False),
            ),
            mutually_exclusive=[
                ["guid", "name"],
                ["guid", "glossary"],
                ["guid", "glossary_qualified_name"],
                ["guid", "glossary_guid"],
                ["glossary", "glossary_qualified_name", "glossary_guid"],
            ],
            required_one_of=[
                ["guid", "glossary", "glossary_qualified_name", "glossary_guid"],
            ],
            supports_check_mode=True,
        )

        self.guid: Optional[str] = self.get_param("guid")
        self.name: Optional[str] = self.get_param("name")
        self.glossary: Optional[str] = self.get_param("glossary")
        self.glossary_qualified_name: Optional[str] = self.get_param(
            "glossary_qualified_name",
        )
        self.glossary_guid: Optional[str] = self.get_param("glossary_guid")

        self.terms: List[Dict[str, Any]] = []

    def process(self) -> None:
        client = AtlasGlossaryClient(self.api_client)

        found: List[AtlasGlossaryTerm] = []
        if self.guid:
            term = client.get_term(self.guid)
            if term is not None:
                found.append(term)
        else:
            glossary = resolve_glossary(
                client,
                name=self.glossary,
                qualified_name=self.glossary_qualified_name,
                guid=self.glossary_guid,
            )
            found = client.find_terms(str(glossary.guid), name=self.name)

        self.terms = [to_dict(term) for term in found]


def main():
    result = AtlasGlossaryTermInfoModule()

    output: Dict[str, Any] = dict(
        changed=False,
        terms=result.terms,
    )

    if result.debug_log:
        output.update(
            sdk_out=result.log_out,
            sdk_out_lines=result.log_lines,
        )

    result.module.exit_json(**output)


if __name__ == "__main__":
    main()
