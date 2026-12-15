# Week 8 Test Log – Session 24

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| a. Add EMP901 | Employee saves and appears in the directory. | EMP901 was added successfully and appeared in the directory. | Pass |
| b. Duplicate EMP901 | System displays an error; no duplicate is created. | An error message indicated that the employee already exists. | Pass |
| c. Invalid employee code (BAD) | System displays "Use EMP followed by digits"; nothing is saved. | The validation error appeared as expected. | Pass |
| d. Blank full name | System displays "This field is required"; nothing is saved. | The required-field error appeared. | Pass |
| e. Edit EMP901 | Employee code is not editable. | Employee code field was not displayed on the edit form. | Pass |
| f. Update employee | Department changes to Logistics and Active is unticked. | Changes were saved successfully. | Pass |
| g. Verify changes | Only one EMP901 exists, with Logistics department and inactive status. | EMP901 appeared once with Logistics department and Inactive status. | Pass |
| h. Check page source | Form uses POST and contains a CSRF token. | Both `method="post"` and `csrfmiddlewaretoken` were found. | Pass |
| i. Add instructions | A paragraph explaining the employee code format appears above the form. | The paragraph was added to the employee form template. | Pass |
| j. Delete EMP901 | EMP901 is deleted through Django Admin; original employees remain. | EMP901 was deleted, and the original four employees remained in the directory. | Pass |