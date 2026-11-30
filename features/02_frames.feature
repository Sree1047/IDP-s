@prerequisites
Feature: Enter the stored ID inside a frame

  Scenario: Stored user ID is typed into the text box of the iframe
    Given I open the frames page
    When I enter the stored ID in the frame text box
    Then the frame text box contains the stored ID
