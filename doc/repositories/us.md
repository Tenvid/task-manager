- [x] US-repositories-1: As a user I want my created tasks to be saved so that I can find them again later.
  - [x] T-1: The repository contract cannot be instantiated directly. (`test_task_repository_cannot_be_instantiated`)
  - [x] T-2: The in-memory repository is a TaskRepository. (`test_in_memory_task_repository_is_a_task_repository`)
  - [x] T-3: Saving a task assigns it an id. (`test_save_assigns_an_id_to_the_task`)
  - [x] T-4: Each saved task gets a different id. (`test_each_saved_task_gets_a_different_id`)
  - [x] T-5: A saved task can be found again by its id, with the same data it was saved with. (`test_saved_task_can_be_found_by_its_id`)
  - [x] T-6: Looking for an id that was never saved returns None. (`test_get_returns_none_for_an_id_that_was_never_saved`)
  - [x] T-7: All saved tasks can be listed, in the order they were saved. (`test_get_all_returns_saved_tasks_in_the_order_they_were_saved`)
  - [x] T-8: Saving does not modify the given task. (`test_save_does_not_modify_the_given_task`)

- [x] US-repositories-2: As a user I want to save changes to a task I already saved so that I find it updated later.
  - [x] T-1: Saving an already saved task keeps its id. (`test_save_keeps_the_id_of_an_already_saved_task`)
  - [x] T-2: A task found by its id after saving a change has the changed data. (`test_saved_change_can_be_found_by_its_id`)
  - [x] T-3: Saving a change does not add a new task; get_all lists it in its original position. (`test_saving_a_change_keeps_the_task_in_its_original_position`)
  - [x] T-4: Saving a task whose id was never saved is rejected with KeyError. (`test_save_rejects_a_task_whose_id_was_never_saved`)

- [x] US-repositories-3: As a user I want to delete a saved task so that it no longer appears among my tasks.
  - [x] T-1: A deleted task can no longer be found by its id. (`test_deleted_task_can_no_longer_be_found_by_its_id`)
  - [x] T-2: A deleted task no longer appears in get_all, and the remaining tasks keep their order. (`test_get_all_returns_the_remaining_tasks_in_order_after_a_delete`)
  - [x] T-3: Deleting an id that is not saved (never saved or already deleted) is rejected with KeyError. (`test_delete_rejects_an_id_that_was_never_saved`, `test_delete_rejects_an_id_that_was_already_deleted`)
  - [x] T-4: The id of a deleted task is not reused for new tasks. (`test_save_does_not_reuse_the_id_of_a_deleted_task`)

- [ ] US-repositories-4: As a user I want to search my saved tasks by title so that I can quickly find the ones I am looking for.
