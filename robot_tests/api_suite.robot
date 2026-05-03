*** Settings ***
Documentation       BDD-style API test suite using Robot Framework
...                 Tests the JSONPlaceholder REST API
...                 Demonstrates keyword-driven testing approach

Library             RequestsLibrary
Library             Collections
Library             OperatingSystem

Suite Setup         Create Session    jsonplaceholder    https://jsonplaceholder.typicode.com
Suite Teardown      Delete All Sessions


*** Variables ***
${BASE_URL}         https://jsonplaceholder.typicode.com
${USER_ENDPOINT}    /users
${POST_ENDPOINT}    /posts
${VALID_USER_ID}    1
${INVALID_USER_ID}  99999


*** Test Cases ***

Get All Users Returns 200
    [Documentation]    Verify GET /users returns HTTP 200 with a non-empty list
    [Tags]    api    smoke    regression
    ${response}=    GET On Session    jsonplaceholder    ${USER_ENDPOINT}
    Status Should Be    200    ${response}
    ${users}=    Convert To List    ${response.json()}
    Should Not Be Empty    ${users}

Get Single User Returns Correct Data
    [Documentation]    Verify GET /users/1 returns user with id=1
    [Tags]    api    regression
    ${response}=    GET On Session    jsonplaceholder    ${USER_ENDPOINT}/${VALID_USER_ID}
    Status Should Be    200    ${response}
    ${user}=    Set Variable    ${response.json()}
    Should Be Equal As Numbers    ${user}[id]    ${VALID_USER_ID}
    Dictionary Should Contain Key    ${user}    name
    Dictionary Should Contain Key    ${user}    email

Get Nonexistent User Returns 404
    [Documentation]    Verify invalid user ID returns HTTP 404
    [Tags]    api    negative    regression
    ${response}=    GET On Session    jsonplaceholder    ${USER_ENDPOINT}/${INVALID_USER_ID}
    ...             expected_status=any
    Status Should Be    404    ${response}

Create New Post Returns 201
    [Documentation]    Verify POST /posts creates a resource and returns 201
    [Tags]    api    smoke
    &{payload}=    Create Dictionary
    ...            title=SDET Automation Test
    ...            body=Automated via Robot Framework
    ...            userId=1
    ${response}=    POST On Session    jsonplaceholder    ${POST_ENDPOINT}    json=${payload}
    Status Should Be    201    ${response}
    ${post}=    Set Variable    ${response.json()}
    Dictionary Should Contain Key    ${post}    id
    Should Be Equal As Strings    ${post}[title]    SDET Automation Test

Filter Posts By User ID
    [Documentation]    Verify filtering posts by userId returns correct subset
    [Tags]    api    regression
    &{params}=    Create Dictionary    userId=1
    ${response}=    GET On Session    jsonplaceholder    ${POST_ENDPOINT}    params=${params}
    Status Should Be    200    ${response}
    ${posts}=    Convert To List    ${response.json()}
    Should Not Be Empty    ${posts}
    FOR    ${post}    IN    @{posts}
        Should Be Equal As Numbers    ${post}[userId]    1
    END

Validate User Schema Contains Required Fields
    [Documentation]    All user objects must contain required fields (schema validation)
    [Tags]    api    regression
    ${response}=    GET On Session    jsonplaceholder    ${USER_ENDPOINT}
    Status Should Be    200    ${response}
    ${users}=    Convert To List    ${response.json()}
    FOR    ${user}    IN    @{users}
        Dictionary Should Contain Key    ${user}    id
        Dictionary Should Contain Key    ${user}    name
        Dictionary Should Contain Key    ${user}    email
        Dictionary Should Contain Key    ${user}    username
    END

Response Time Is Within Acceptable Limit
    [Documentation]    API response time should be under 3 seconds
    [Tags]    api    performance
    ${response}=    GET On Session    jsonplaceholder    ${USER_ENDPOINT}
    Status Should Be    200    ${response}
    ${elapsed}=    Set Variable    ${response.elapsed.total_seconds()}
    Should Be True    ${elapsed} < 3.0
    ...    msg=Response time ${elapsed}s exceeded 3s threshold


*** Keywords ***

Status Should Be
    [Arguments]    ${expected_status}    ${response}
    Should Be Equal As Strings    ${response.status_code}    ${expected_status}
    ...    msg=Expected ${expected_status}, got ${response.status_code}
