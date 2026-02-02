from behave import given, when, then
from pages.api_page import ApiPage
from factories.note_factory import NoteFactory
import json

api_page = ApiPage(base_url='http://localhost:8000')

@given("I have a valid note payload")
def step_valid_note(context):
    context.note_data = NoteFactory.valid_note()

@given("I have an invalid note payload")
def step_invalid_note(context):
    context.note_data = NoteFactory.invalid_note()

@when("I send a request to create the note")
def step_create_note(context):
    response = api_page.create_note(context.note_data)
    context.response = response.json()
    context.status_code = response.status_code

@then("the response status code should be {expected_codes}")
def step_check_status_code(context, expected_codes):
    codes = map(int, expected_codes.split(' or '))
    assert context.status_code in codes, f"Expected status code {expected_codes}, but got {context.status_code}"

@then("the response should contain the created note details")
def step_created_note_details(context):
    assert 'id' in context.response, "Response does not contain note ID"
    assert context.response['title'] == context.note_data['title'], "Incorrect title in response"
    assert context.response['content'] == context.note_data['content'], "Incorrect content in response"

@then("the response should contain the correct title")
def step_correct_title(context):
    assert context.response['title'] == context.note_data['title'], "Incorrect title in response"

@then("the response should contain an empty list of notes")
def step_empty_list(context):
    assert len(context.response) == 0, "List is not empty"

@then("the response should contain a non-empty list of notes")
def step_non_empty_list(context):
    assert len(context.response) > 0, "List is empty"

@then("the response should contain the correct note details")
def step_correct_note_details(context):
    assert context.response['id'] == context.note_id, "Incorrect note ID"
    assert context.response['title'] == context.note_data['title'], "Incorrect title"
    assert context.response['content'] == context.note_data['content'], "Incorrect content"

@then("the note should no longer exist")
def step_note_deleted(context):
    response = api_page.get_note_by_id(context.note_id)
    assert response.status_code == 404, "Note still exists after deletion"

# Вспомогательные шаги

@given("no notes exist")
def step_no_notes_exist(context):
    # Убедимся, что перед проверкой списка заметок он пуст
    response = api_page.delete_all_notes()
    assert response.status_code == 200, "Failed to clean up existing notes"

@given("some notes already exist")
def step_some_notes_exist(context):
    # Создаем несколько заметок для проверки
    for _ in range(3):
        note_data = NoteFactory.valid_note()
        api_page.create_note(note_data)

@given("a note exists with a specific ID")
def step_note_exists_with_id(context):
    note_data = NoteFactory.valid_note()
    response = api_page.create_note(note_data)
    context.note_id = response.json()['id']
    context.note_data = note_data

@given("no note exists with a specific ID")
def step_no_note_exists_with_id(context):
    context.note_id = 99999  # Некорректный ID

@when("I retrieve all notes")
def step_retrieve_all_notes(context):
    response = api_page.get_all_notes()
    context.response = response.json()
    context.status_code = response.status_code

@when("I retrieve the note by its ID")
def step_retrieve_note_by_id(context):
    response = api_page.get_note_by_id(context.note_id)
    context.response = response.json()
    context.status_code = response.status_code

@when("I attempt to retrieve the note by that ID")
def step_attempt_to_retrieve_note_by_id(context):
    response = api_page.get_note_by_id(context.note_id)
    context.status_code = response.status_code

@when("I update the note using that ID")
def step_update_note_using_id(context):
    new_note_data = NoteFactory.valid_note()
    response = api_page.update_note(context.note_id, new_note_data)
    context.response = response.json()
    context.status_code = response.status_code

@when("I attempt to update the note using that ID")
def step_attempt_to_update_note_using_id(context):
    new_note_data = NoteFactory.valid_note()
    response = api_page.update_note(context.note_id, new_note_data)
    context.status_code = response.status_code

@when("I delete the note using that ID")
def step_delete_note_using_id(context):
    response = api_page.delete_note(context.note_id)
    context.status_code = response.status_code

@when("I attempt to delete the note using that ID")
def step_attempt_to_delete_note_using_id(context):
    response = api_page.delete_note(context.note_id)
    context.status_code = response.status_code
