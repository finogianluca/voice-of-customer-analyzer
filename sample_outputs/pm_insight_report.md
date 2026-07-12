# FlowPay Voice of Customer Insight Report

## Executive Summary

Analyzed 30 customer feedback items using a local LLM pipeline.

## Category Breakdown

- Feature Request: 10
- UX Issue: 10
- Performance Issue: 9
- General Pain Point: 1

## Product Area Breakdown

- Bank Sync: 5
- Invoices: 4
- Dashboard: 4
- Cashflow Forecasting: 4
- Tax Reports: 4
- Notifications: 4
- Transaction Categorization: 3
- Multi-account Management: 2

## Severity Breakdown

- Medium: 19
- Low: 8
- High: 3

## Roadmap Relevance Breakdown

- High: 22
- Medium: 7
- Low: 1

## Roadmap Candidates

### Bank Sync

Frequency: 5

Evidence:
- Feedback: "My bank connection disconnects every few days and I have to reconnect it."
  - Core issue: Inconsistent stability of the bank integration leading to frequent disconnections.
  - PM action: Investigate and prioritize the optimization or replacement of the bank integration API to improve reliability and reduce disconnection frequency.
- Feedback: "Plaid sync fails with my Belgian bank."
  - Core issue: The product does not support syncing with Belgian banks.
  - PM action: Investigate adding support for Belgian banks in the Plaid sync feature.
- Feedback: "Transactions sometimes appear duplicated."
  - Core issue: Duplicate transactions are appearing, causing confusion and potential data integrity issues.
  - PM action: Investigate and resolve the root cause of duplicate transactions. Consider implementing a transaction reconciliation process to ensure accuracy.

Suggested next step: Review this area as a potential roadmap candidate.

### Invoices

Frequency: 4

Evidence:
- Feedback: "I need recurring invoices for monthly clients."
  - Core issue: Clients require a convenient way to receive recurring invoices on a monthly basis.
  - PM action: Implement an option within the settings for clients to request recurring billing, and enhance the invoice generation process to accommodate this feature.
- Feedback: "Would love automatic payment reminders for clients."
  - Core issue: Clients need automated payment reminder notifications to ensure timely payments.
  - PM action: Implement a feature that sends automatic payment reminders for clients.
- Feedback: "The PDF invoices look unprofessional."
  - Core issue: Inconsistent and unprofessional appearance of PDF invoices, impacting user satisfaction.
  - PM action: Revise the invoice design to improve professionalism and consistency across different platforms. Conduct usability tests with users to gather feedback on preferred styles and ensure accessibility.

Suggested next step: Review this area as a potential roadmap candidate.

### Dashboard

Frequency: 4

Evidence:
- Feedback: "The dashboard is too crowded and I can’t find my upcoming payments."
  - Core issue: Users struggle to locate their upcoming payments due to a cluttered dashboard.
  - PM action: Implement better organization and categorization of payment information in the dashboard to improve usability.
- Feedback: "Graphs take too long to load."
  - Core issue: User experience is negatively impacted by slow graph loading times, which could lead to user frustration and decreased engagement.
  - PM action: Investigate and optimize the backend processes that affect graph load times. Consider implementing caching mechanisms to reduce the load on servers during repeated visits or refreshes.
- Feedback: "Love the dashboard but I want simpler KPI cards."
  - Core issue: Users desire simplified and easier-to-use Key Performance Indicator (KPI) card functionality within the dashboard.
  - PM action: Design a feature to create simpler KPI cards for users, prioritizing this on the product roadmap.

Suggested next step: Review this area as a potential roadmap candidate.

### Cashflow Forecasting

Frequency: 4

Evidence:
- Feedback: "Forecasts seem inaccurate when invoices are overdue."
  - Core issue: Inaccurate forecasting due to delayed invoice processing.
  - PM action: Investigate and optimize the algorithm responsible for generating forecasts, especially when invoices are overdue. Implement a notification system to alert users of potential forecast inaccuracies.
- Feedback: "I want to simulate best and worst-case scenarios."
  - Core issue: Users need the ability to simulate both the best and worst-case scenarios for their product.
  - PM action: Add functionality to allow users to easily set up and run simulations of different scenarios within the current platform.
- Feedback: "Forecast doesn’t account for subscriptions."
  - Core issue: The forecasting feature does not accurately consider subscription-based usage patterns, leading to inaccurate results and frustration.
  - PM action: Investigate how subscriptions are integrated into the forecasting model. Consider adding a setting or option within the settings menu where users can specify whether their data should include subscription-based activities for accurate forecasts.

Suggested next step: Review this area as a potential roadmap candidate.

### Tax Reports

Frequency: 4

Evidence:
- Feedback: "Exported tax reports are missing VAT details."
  - Core issue: VAT details are not included in exported tax reports, leading to incomplete information.
  - PM action: Investigate and fix the export process to ensure all necessary details (including VAT) are included in exported tax reports.
- Feedback: "Tax categories are confusing for self-employed users."
  - Core issue: The tax category selection process is complex and user-unfriendly for self-employed individuals, leading to confusion.
  - PM action: Investigate ways to simplify the tax categories and provide clearer instructions or tooltips. Consider redesigning the interface to make it more intuitive.
- Feedback: "Need country-specific tax templates."
  - Core issue: Customers require customized tax calculation tools tailored to specific countries.
  - PM action: Develop and implement a feature allowing users to upload or generate country-specific tax templates for seamless tax calculations.

Suggested next step: Review this area as a potential roadmap candidate.

### Notifications

Frequency: 4

Evidence:
- Feedback: "Budget alerts arrive too late."
  - Core issue: The system's alert latency is high, causing budget notifications to be delivered after the actual budget usage exceeds limits.
  - PM action: Investigate and optimize backend processes to reduce alert latency. Prioritize improvements in customer experience related to budget alerts.
- Feedback: "Too many push notifications. Let me customize them."
  - Core issue: Users desire personalized control over the frequency and types of push notifications they receive.
  - PM action: Implement a settings page where users can customize notification preferences, including customizing which apps or features trigger notifications, setting limits on daily/weekly notifications for each app, and allowing users to manage notifications in bulk for multiple apps at once.
- Feedback: "Please notify me before invoices are due."
  - Core issue: Need for timely notification of invoice due dates to avoid financial surprises.
  - PM action: Implement a system that sends reminders or notifications before invoices are due.

Suggested next step: Review this area as a potential roadmap candidate.

### Transaction Categorization

Frequency: 3

Evidence:
- Feedback: "The app keeps categorizing Uber rides as food."
  - Core issue: The user interface is misclassifying Uber ride types, which can cause confusion and affect the overall user experience.
  - PM action: Investigate why Uber rides are being incorrectly categorized as food. Optimize or update the app's categorization logic to ensure accurate classification of different types of trips.
- Feedback: "Bulk editing categories would save me hours."
  - Core issue: Users desire a more efficient method for managing and updating category data, which can significantly reduce their time spent on administrative tasks.
  - PM action: Implement bulk editing functionality in the next development cycle to enhance user productivity.
- Feedback: "AI suggestions for categories are often wrong."
  - Core issue: The AI categorization system frequently produces inaccurate results, leading to user frustration and misclassification of data.
  - PM action: Investigate and improve the machine learning models used for category suggestions. Conduct A/B testing with different algorithms to identify the most accurate one solution.

Suggested next step: Review this area as a potential roadmap candidate.

### Multi-account Management

Frequency: 2

Evidence:
- Feedback: "I can’t merge business and personal accounts into one view."
  - Core issue: Users are unable to combine their personal and business account views, which could lead to a disjointed user experience.
  - PM action: Investigate the technical limitations preventing the merging of accounts and explore ways to implement this feature in future updates.
- Feedback: "Switching between accounts is too slow."
  - Core issue: User experience degradation due to account switching operations taking longer than expected.
  - PM action: Investigate and optimize the performance of the code responsible for switching between accounts, focusing on user interface rendering and backend API calls. Prioritize addressing this issue in the upcoming release cycle.

Suggested next step: Review this area as a potential roadmap candidate.

