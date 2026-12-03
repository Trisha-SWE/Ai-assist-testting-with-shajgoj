@offline
Feature: Deterministic Shajgoj-inspired fixture rules
  Scenario: OFF-01A Valid case-insensitive partial match
    When I search for "sUNScReEN"
    Then the matching product IDs are "laneige"

  Scenario: OFF-01B Unmatched input
    When I search for "xyzabc123"
    Then the page model has no matching products

  Scenario: OFF-01C Empty search
    When I submit blank search
    Then the matching product IDs are "laneige hotnude bob shade27 threshold"

  Scenario: OFF-02 Inclusive price endpoints
    Given the active price range is 299 to 335
    When I list products using selling price
    Then the matching product IDs are "laneige hotnude bob shade27"

  Scenario: OFF-03 Price basis changes membership in both directions
    Given the active price range is 300 to 400
    When I list products using original price
    Then the matching product IDs are "laneige bob"
    When I list products using selling price
    Then the matching product IDs are "shade27"

  Scenario: OFF-04 Remove one filter and reset all
    Given the active price range is 300 to 400
    And the active brand is "Swiss Beauty"
    When I list products using selling price
    Then the matching product IDs are "shade27"
    When I remove the price filter
    And I list products using selling price
    Then the matching product IDs are "hotnude shade27 threshold"
    When I clear all filters
    And I list products using selling price
    Then the matching product IDs are "laneige hotnude bob shade27 threshold"

  Scenario: OFF-05 Quantity floor
    When I add hotnude
    And I decrement hotnude
    Then hotnude quantity is 1

  Scenario: OFF-06A Exact eligible delivery threshold
    When I add threshold
    Then Swiss Beauty has 0 BDT remaining to the 999 BDT threshold

  Scenario: OFF-06B Mixed-brand delivery shortfall
    When I add hotnude
    And I add bob
    Then the bag total is 598 BDT
    And Swiss Beauty has 700 BDT remaining to the 999 BDT threshold

  Scenario: OFF-07 Quantity arithmetic, snapshot persistence and removal
    When I add hotnude
    And I add bob
    And I add bob
    And I restore the bag from its saved snapshot
    Then bob quantity is 2
    And the bag total is 897 BDT
    When I remove bob from the bag
    And I remove hotnude from the bag
    Then the bag is empty

  Scenario: OFF-08 Stock handling and discount rounding
    When I add shade27
    Then shade27 quantity is 0
    And shade27 saves 115 BDT at 26 percent

  Scenario: OFF-09 Category and price sorting
    Given the active category is "Makeup"
    When I list products using selling price
    Then the selling prices are "299 299 335 999"
    When I sort descending
    Then the selling prices are "999 335 299 299"
