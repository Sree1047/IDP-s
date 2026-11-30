@prerequisites
Feature: Collect user data from the web table and create the user through the API

  Scenario: Name from DemoQA web table is absent in GET responses and a user is created via POST
    Given I read the first name and last name from the first row of the web table
    When I fetch the users from all configured API pages
    Then the name should not be present in any of the API responses
    When I create a user through the POST API with that name
    Then the user is created and its ID is stored and printed
