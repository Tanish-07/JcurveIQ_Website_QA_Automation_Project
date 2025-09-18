# Test Plan: JcurveIQ Public Website

**Document Version:** 1.1
**Author:** Tanish
**Date:** 2025-09-18

---

## 1. 📝 Introduction

This document outlines the testing strategy for the JcurveIQ public-facing website (jcurveiq.com). The purpose of this project is to perform a high-level functional assessment to ensure the website provides a clear, professional, and seamless experience for prospective customers. It serves as a practical demonstration of a structured approach to Quality Assurance.

---

## 2. 🎯 Objectives

-   Verify the functionality of key navigation links in the footer.
-   Ensure that placeholder "Coming Soon!" pages are rendering correctly.
-   Validate the basic functionality of the "Schedule Your Demo" lead generation form's dropdown menu.
-   Develop a small, scalable automation suite for regression testing of critical paths.

---

## 3. 🗺️ Scope

### In-Scope Features:
-   **Footer Navigation:** Functionality of links in the "Company" section of the footer.
-   **Lead Generation Form:** Interaction with the "Assets Under Management" dropdown.
-   **Page Redirection:** Verification that specific links correctly navigate to the "Coming Soon!" page.
-   **Cross-Browser Compatibility:** High-level checks on the latest versions of Chrome and Firefox.

### Out-of-Scope Features:
-   Performance, load, or stress testing.
-   In-depth form validation testing.
-   Multi-page navigation testing for legal documents.
-   Security vulnerability scanning.
-   Back-end API testing.

---

## 4. 🧪 Testing Approach

This project will utilize a hybrid approach:

-   **Manual Testing:** Exploratory testing will be conducted to identify usability issues and visual defects. Structured test cases (outlined below) will be executed for user flows.
-   **Automated Testing:** A small set of critical-path test cases will be automated using a Python-based framework (Selenium + Pytest) to form a regression suite.

---

## 5. 🛠️ Tools & Environment

-   **Test Case Management:** Markdown files within a Git repository.
-   **Automation Framework:** Python, Selenium, Pytest.
-   **Browsers:** Google Chrome (latest), Mozilla Firefox (latest).
-   **Operating System:** [Your OS, e.g., Windows 11, macOS Sonoma]

---

## 6.  deliverables

-   `Test Plan.md` (This document)
-   `Test Cases.md`
-   A complete test automation framework hosted on GitHub.
-   A `README.md` file in the GitHub repository detailing the project and instructions.