@appointment
Feature: Make a CURA appointment for a facility

  # The facility is supplied per run (-D facility=<name>) so run_tests.py can run
  # one process per Excel row in parallel.
  Scenario: Book an appointment for the facility on a future date
    Given I am logged in to the CURA Healthcare service
    When I book an appointment for the selected facility with the stored name and ID as comment
    Then the appointment confirmation page shows the entered details
    And a snapshot of the confirmation page is captured
