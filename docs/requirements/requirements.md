# Desktop Application Requirements

## 1. Overview

Desktop application for working with the public NACP API.

The application does not require user authentication.

## 2. User Stories

### US-001 Search Declarants by EDRPOU

User Story: As a user, I want to search by an organization's EDRPOU code so that I can retrieve all declarants related to that organization.

Acceptance Criteria:
- Search is performed by EDRPOU code;
- The application validates the input;
- Matching declarants are displayed in a table;
- Empty results are handled gracefully.

Priority: Critical.

### US-002 Filter New Candidates

User Story: As a user, I want to filter the search results to show only new candidates for positions so that I can quickly identify newly appointed or applying officials.

Acceptance Criteria:
- Filter is available after an EDRPOU search;
- The filter updates the current result set;
- The filter can be enabled or disabled.

Priority: High.

### US-003 View Declarant Summary

User Story: As a user, I want to open a short summary for any declarant so that I can quickly review key information and access the official declaration page.

Acceptance Criteria:
- Summary contains the most important available fields;
- A link to the official declarant page is provided;
- The official page opens in the default web browser.

Priority: High.