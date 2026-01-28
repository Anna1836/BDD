Feature: Notes Management

  Scenario: Successful note creation with valid data
    Given I have a valid note payload
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain the created note details

  Scenario: Unsuccessful note creation with invalid data
    Given I have an invalid note payload
    When I send a request to create the note
    Then the response status code should be 400 or 422

  Scenario: Get empty notes list
    Given no notes exist
    When I retrieve all notes
    Then the response status code should be 200
    And the response should contain an empty list of notes

  Scenario: Get non-empty notes list
    Given some notes already exist
    When I retrieve all notes
    Then the response status code should be 200
    And the response should contain a non-empty list of notes

  Scenario: Retrieve note by valid ID
    Given a note exists with a specific ID
    When I retrieve the note by its ID
    Then the response status code should be 200
    And the response should contain the correct note details

  Scenario: Attempt to retrieve note by invalid ID
    Given no note exists with a specific ID
    When I attempt to retrieve the note by that ID
    Then the response status code should be 404

  Scenario: Update note with valid ID
    Given a note exists with a specific ID
    When I update the note using that ID
    Then the response status code should be 200
    And the response should reflect the changes

  Scenario: Attempt to update note with invalid ID
    Given no note exists with a specific ID
    When I attempt to update the note using that ID
    Then the response status code should be 404

  Scenario: Delete note with valid ID
    Given a note exists with a specific ID
    When I delete the note using that ID
    Then the response status code should be 200
    And the note should no longer exist

  Scenario: Attempt to delete note with invalid ID
    Given no note exists with a specific ID
    When I attempt to delete the note using that ID
    Then the response status code should be 404

