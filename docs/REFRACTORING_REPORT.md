# Library Management System Refactoring Report

## 1. Purpose
This project is being improved by applying these software design principles:
- SOC (Separation of Concerns): each module should focus on one responsibility.
- SSoT (Single Source of Truth): shared values such as file names and defaults should live in one place.
- DRY (Don’t Repeat Yourself): repeated input, validation, and formatting logic should be reused.
- KISS (Keep It Simple): the structure should stay clear and easy to understand.

## 2. Current Project Review
The project already has a basic modular structure:
- main.py: menu flow and program entry point
- admin.py: admin operations
- student.py: student operations
- book.py: book operations
- storage.py: JSON file read/write logic

## 3. Problems Observed
The current code works, but there are still opportunities to improve:
- Repeated input and printing patterns across several modules
- Repeated file names and default record fields scattered in code
- Some logic is mixed inside UI and data handling
- The main flow could be simpler and easier to extend

## 4. Refactoring Plan
### A. New files to add
1. constants.py
   - Central place for JSON file names and shared default values
2. helpers.py
   - Shared functions for printing headers, prompting input, and basic validation

### B. Files to update
1. storage.py
   - Use shared constants for file paths and data handling
2. admin.py
   - Reuse shared helpers and central defaults
3. student.py
   - Reuse shared helpers and central defaults
4. book.py
   - Reuse shared helpers and central defaults
5. main.py
   - Keep the entry flow simple and rely on shared helpers

## 5. Expected Outcome
After this refactor:
- The project will be easier to read and maintain
- New features can be added with less duplication
- Data constants will be managed from one place
- Menus and validation will behave more consistently

## 6. Implementation Order
1. Create shared constants and helper utilities
2. Update storage and controllers to use them
3. Simplify main menu flow
4. Verify the app still runs correctly
