@failure_demo
Feature: Failure screenshot demonstration

  Scenario: Deliberately failing UI check produces a failure screenshot
    Given I open the frames page
    Then the frame text box contains the text "this-will-not-match"
