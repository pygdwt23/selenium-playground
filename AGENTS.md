# Repository guidance

## Purpose and scope

- This repository contains Python/pytest/Selenium UI automation for the public TestMu AI Selenium Playground. The application itself is external; keep changes focused on this test repository.
- Follow the existing Page Object Model: page objects live under `pages/`, while scenario setup, actions across pages, and behavioral assertions belong in `tests/`.
- Prefer the newer page objects under `pages/playground_demos/` for new demo coverage. Avoid broad renames or unrelated cleanup of the legacy page objects unless the task requires it.

## Test design

- Cover user workflows, not isolated clicks: assert the visible result or meaningful state change after actions, and include relevant validation/negative paths.
- Keep locators and reusable page-specific actions in the corresponding page object. Keep test functions readable and focused on scenario intent and expected outcomes.
- Use explicit Selenium waits for observable conditions. Do not add fixed `time.sleep()` delays or silently skip actions when an element is missing; a required control or result should fail clearly.
- Use deterministic inputs and isolate test side effects. For downloads, temporary files, or records created on the live demo, use unique or temporary data where practical.
- The site under test is live and third-party controlled. Preserve assertions that represent the intended behavior; investigate whether a failure is caused by application changes, timing, browser compatibility, or the test before changing expectations.

## Configuration and secrets

- The root `config.json` selects the browser. Local Chrome, Edge, and Firefox are supported by the fixture; Safari uses BrowserStack.
- BrowserStack credentials must come from `BROWSERSTACK_USERNAME` and `BROWSERSTACK_ACCESS_KEY` environment variables. Never add credentials, access keys, or generated BrowserStack configuration containing secrets to source control.
- Do not stage or commit unrelated local artifacts such as IDE files, logs, downloads, or Python cache directories.

## Style and verification

- Match the surrounding Python style: four-space indentation, `snake_case` functions and variables, and descriptive page-object methods.
- Install dependencies with `python -m pip install -r requirements.txt` in an isolated virtual environment.
- Run the narrowest relevant pytest suite first, then broaden validation when warranted. Useful commands:

  ```powershell
  python -m pytest --collect-only -q
  python -m pytest -q tests/test_playground_interactions.py
  python -m pytest -q tests/test_playground_workflows.py
  python -m pytest -q
  ```

- Browser tests launch headed by default and require network access to the live demo site. Report environmental or third-party failures distinctly from test code failures; do not claim a suite passed unless it was run.