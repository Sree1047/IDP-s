*** Settings ***
Documentation     Robot Framework (L3) version of the full flow. URLs, browser and facilities
...               all come from config.ini / Excel through CapstoneLibrary (no hardcoded data).
...               Run: robot --pythonpath . --variable BROWSER:chrome --outputdir reports/robot robot
Library           SeleniumLibrary    timeout=15s
Library           CapstoneLibrary.py
Library           OperatingSystem
Suite Teardown    Close All Browsers

*** Variables ***
${BROWSER}        ${EMPTY}

*** Test Cases ***
Web Table Name Is Not In API And Id Is Entered In Frame
    ${browser}=    Resolve Browser
    ${table_url}=     Get Config Value    urls    webtables
    ${frames_url}=    Get Config Value    urls    frames
    Open Framework Browser    ${browser}    ${table_url}
    Maximize Browser Window
    Wait Until Element Is Visible    css:table tbody tr:first-child td
    ${first}=    Get Text    css:table tbody tr:first-child td:nth-child(1)
    ${last}=     Get Text    css:table tbody tr:first-child td:nth-child(2)
    Should Not Be Empty    ${first}
    Should Not Be Empty    ${last}
    ${count}=    Fetch All Users
    Should Be True    ${count} > 0
    Name Should Not Be In Api Users    ${first}    ${last}
    ${id}=    Create User And Store Id    ${first}    ${last}
    Should Not Be Empty    ${id}
    Go To    ${frames_url}
    Select Frame    id:singleframe
    Input Text    css:input[type='text']    ${id}
    Textfield Value Should Be    css:input[type='text']    ${id}
    Unselect Frame
    [Teardown]    Close All Browsers

Book Appointment For Every Facility In Excel
    ${browser}=    Resolve Browser
    ${facilities}=    Get Facility Names
    Should Not Be Empty    ${facilities}
    FOR    ${facility}    IN    @{facilities}
        Open Framework Browser    ${browser}
        ${snapshot}=    Book And Verify Appointment    ${facility}
        File Should Exist    ${snapshot}
        Close Browser
    END

*** Keywords ***
Resolve Browser
    [Documentation]    Browser from --variable BROWSER:<name>, else the default in config.ini.
    ${default}=    Get Config Value    browser    default
    ${browser}=    Set Variable If    '${BROWSER}' == ''    ${default}    ${BROWSER}
    RETURN    ${browser}
