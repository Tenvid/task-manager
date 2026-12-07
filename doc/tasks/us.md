- [x] US-tasks-1: As a user I want to create a task with a title so that I can keep track of what I have to do.
  - [x] T-1: Creating a task returns a Task. (`test_create_task_returns_a_task`)
  - [x] T-2: The task keeps the given title. (`test_create_task_keeps_the_given_title`)
  - [x] T-3: A newly created task has no id until it is saved; the id is assigned by the repository (US-repositories-1). (`test_create_task_has_no_id_until_it_is_saved`)
  - [x] T-5: An empty title is rejected with ValueError. (`test_task_with_invalid_title_raises_value_error[empty]`)
  - [x] T-6: A blank title is rejected with ValueError. (`test_task_with_invalid_title_raises_value_error[blank]`)
  - [x] T-7: The title is trimmed of surrounding whitespace. (`test_task_trims_surrounding_whitespace_from_title`)
  - [x] T-9: A Task cannot be built with an invalid title, whichever way it is created. (`test_task_with_invalid_title_raises_value_error[empty]`, `test_task_with_invalid_title_raises_value_error[blank]`, `test_task_trims_surrounding_whitespace_from_title`)
  - [x] T-10: `create_task` rejects a None title with TypeError. (`test_create_task_with_none_title_raises_type_error`)

- [x] US-tasks-2: As a user I want my tasks to change only when I save a change so that what I find again is exactly what I saved.
  - [x] T-1: A task cannot be modified once it is built. (`test_task_cannot_be_modified_once_built[title]`, `test_task_cannot_be_modified_once_built[id]`)

- [x] US-tasks-3: As a user I want to mark a task as completed so that I know what I have already done.
  - [x] T-1: A newly created task is not completed. (`test_create_task_is_not_completed`)
  - [x] T-2: Completing a task returns a task marked as completed. (`test_complete_returns_a_completed_task[not_completed]`)
  - [x] T-3: Completing a task keeps all its other fields. (`test_complete_keeps_the_other_fields_of_the_task`)
  - [x] T-4: Completing a task does not modify the original task. (`test_complete_does_not_modify_the_original_task`)
  - [x] T-5: Completing an already completed task keeps it completed. (`test_complete_returns_a_completed_task[already_completed]`)
  - [x] T-6: `completed` cannot be modified once built. (`test_task_cannot_be_modified_once_built[completed]`)

- [x] US-tasks-4: As a user I want to mark a completed task as not completed so that I can fix a task I completed by mistake.
  - [x] T-1: Uncompleting a completed task returns a task marked as not completed. (`test_uncomplete_returns_a_not_completed_task[completed]`)
  - [x] T-2: Uncompleting a task keeps all its other fields. (`test_uncomplete_keeps_the_other_fields_of_the_task`)
  - [x] T-3: Uncompleting a task does not modify the original task. (`test_uncomplete_does_not_modify_the_original_task`)
  - [x] T-4: Uncompleting a task that is not completed keeps it not completed. (`test_uncomplete_returns_a_not_completed_task[not_completed]`)
