# Test Cases: JcurveIQ Website

**Module:** Core Website Functionality
**Test Cycle:** Initial Functional Test

---

### Module 1: Header & Navigation

| Test Case ID | Test Case Title                  | Test Steps                                                                                                                              | Expected Result                                                                                               |
| :----------- | :------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------ |
| JC-NAV-01    | Verify "Request a Free Trial"    | 1. Open the homepage. <br> 2. Click the "Request a Free Trial" button in the header.                                                    | The page scrolls down to the "Schedule Your Demo" form.                                                       |
| JC-NAV-02    | Verify "Watch Demo" Button       | 1. Open the homepage. <br> 2. Click the "> Watch Demo" button below the main title.                                                     | A new page opens displaying the "Coming Soon!" message.                                                       |

---

### Module 2: Demo Request Form

| Test Case ID | Test Case Title                     | Test Steps                                                                                                                                                                 | Expected Result                                                                                                                                           |
| :----------- | :---------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **JC-FORM-01** | **Verify "Assets Under Management" Dropdown** | **1. Navigate to the form. <br> 2. Click on the "Assets Under Management" dropdown field. <br> 3. Select the "$100M - $1B" option.** | **The dropdown menu opens, showing all options. <br> The selected option ("$100M - $1B") is successfully displayed in the field after selection.** |

---

### Module 3: Footer Navigation

| Test Case ID  | Test Case Title                          | Test Steps                                                                                                                | Expected Result                                                                                                                                       |
| :------------ | :--------------------------------------- | :------------------------------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **JC-FOOT-01** | **Verify "Company" Links ("About Us")** | **1. Scroll to the footer. <br> 2. Under "Company," click the "About Us" link.** | **The user is navigated to a new page. The page displays a "Coming Soon!" message and a "Go Back Home" button.** |
| JC-FOOT-02    | Verify Social Media Link (LinkedIn)      | 1. Scroll to the footer. <br> 2. Click the LinkedIn icon.                                                                 | A new tab opens to the official JcurveIQ LinkedIn page. The URL should be `https://www.linkedin.com/...`                                                |
| JC-FOOT-03    | Verify Copyright Text                  | 1. Scroll to the footer.                                                                                                  | The text "© 2025 JcurveIQ. All rights reserved." is present and visible at the bottom left.                                                            |