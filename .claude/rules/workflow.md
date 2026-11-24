# Project Workflow Development

This project will follow a strict TDD philosophy and also follow the notes below. For each step you should do this:

- Generate user stories. Those are sentences that reflect what gives value to the project.
  e.g: As a user, I want a button that I can push and then a new window is shown.

  User stories (also US) must be short, specific and non-redundant. US will be stored in a file so we can follow up and check if they have been already accomplished. The file will be `doc/<lib>/us.md` and has to follow this structure:

  ```
  e.g: - [ ] US-<lib>-1: As a user I want to have a button that opens the login pane.
  ```

  Each US has a sub-list of tasks (T) below it. A T is one behaviour of the US that has to be verified by one or more tests. The T list is the test plan of the US: it is written at the start, when the tests are being planned (after the lib decision, before the first test). Its id is local to the US (`T-1`, `T-2`... restart in every US; outside the file it is cited as `US-<lib>-<n>/T-<m>`):

  ```
  e.g: - [ ] US-<lib>-1: As a user I want to have a button that opens the login pane.
         - [x] T-1: The button is shown. (`test_button_is_shown`)
         - [ ] T-2: Pushing the button opens the login pane.
  ```

  Rules for T:
  - **They are not immutable.** The user can add, remove or reword T while the US is in progress. If a new need appears during the process, ask the user whether a T has to be added (see Notes).
  - **They are created unchecked** (`[ ]`). A T is marked `[x]` only when the refactor of its test (or of all its tests, if it needs more than one) has been approved.
  - **The tests that cover a T are referenced** next to it, when they are written, e.g. `(`test_name`)`. If a T needs several tests, list all of them. If a parametrized test covers several business rules, each rule gets its own T pointing to its case (`test_name[case_id]`).
  - The US is marked `[x]` only when the user confirms it is complete.

> Note: The file will be created after the lib is created. Before, US will be in a generic us.md at the project root. If you modify a lib that exists already, you can write directly to its us.md. When the lib is created, US have to be moved from general file to lib us.md file and removed from general file. While the user stories exist at us.md on project root, they will use the lib id 'temp'. The lib id is the text that identifies where a US belongs (e.g: `A US with lib id 'temp' would be US-temp-1`). When a US is moved, its id has to change so it can match the lib name and US number has to be updated in case it is necessary. Its T lines move with it and keep their ids.

- When US are defined, we must prepare tests for those stories, but before that, we have to think "this change needs a new lib or is it a new part of this lib?".
  In order to decide this we have some questions:
  - This change is a completely new feature unrelated with previous code? If yes, it is a new lib, otherwise; we add it to a pre-existent lib
  - Applying this change to existing code will need behaviour modifications in more than one lib? If yes, it is a new lib, otherwise; we add it to a pre-existent lib

- At this point, we can start creating tests one by one following Arrange, Act, Assert structure. Tests must be simple and for the moment there will be only unit tests. After creating a test, we run it in order to detect that it fails as expected (we create a minimal function if necessary so it can be run) and after that we implement just the minimum code in order to make it pass.

  Minimum, means **minimum**. e.g: If we are testing if a function returns an object of the class A, we just add a `return A()` to the function. The tests will complement each other so we will have functional code at the end.

- When a test is in green, we will start studying ways to refactor the function that it tests so we can make it easier to develop in the future. This stage is mandatory as well as the previous ones.

## Notes

- We will pair program, so you propose changes and I will review and accept/deny/request changes. You will stop at these breakpoints:
  - After a test stage (red, green, refactor)
  - After defining a US.
  - After completing a US
  - After deciding if we will create a new lib/use a pre-existent lib

- Slower is better than faster, you will suggest just one US/test/function at a time
- If during the process of a feature a new problem/change appears, it has to be contemplated and you must ask the user if a new task should be done for the current US
