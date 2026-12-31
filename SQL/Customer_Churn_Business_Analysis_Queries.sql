/*
PROJECT: Customer Churn & Revenue-at-Risk Analysis
STAGE 2: SQL BUSINESS ANALYSIS

Database: customer_churn
Table:    customer_churn_data
Dataset:  85% development dataset (5,986 records)

IMPORTANT:
- This analysis uses the development dataset only.
- Do not query or inspect the 15% holdout test dataset before Stage 10.
- Churn Value = 1 means the customer churned; 0 means the customer was retained.
*/

-- =========================================================
-- 0. DATABASE SETUP
-- =========================================================

CREATE DATABASE IF NOT EXISTS customer_churn;
USE customer_churn;

-- =========================================================
-- 1. OVERALL CUSTOMER CHURN
-- Business question:
-- What is the overall churn rate, and how many customers
-- have churned versus remained with the company?
-- =========================================================

SELECT
    COUNT(*) AS total_customers,
    SUM(`Churn Value`) AS churned_customers,
    COUNT(*) - SUM(`Churn Value`) AS retained_customers,
    ROUND(SUM(`Churn Value`) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customer_churn_data;


-- =========================================================
-- 2. CHURN BY CONTRACT TYPE
-- Business question:
-- Which contract type has the highest customer churn rate?
-- =========================================================

SELECT
    `Contract`,
    COUNT(*) AS total_customers,
    SUM(`Churn Value`) AS churned_customers,
    ROUND(SUM(`Churn Value`) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customer_churn_data
GROUP BY `Contract`
ORDER BY churn_rate DESC;


-- =========================================================
-- 3. CHURN BY CUSTOMER TENURE
-- Business question:
-- How does customer tenure relate to churn?
-- Tenure is grouped into meaningful intervals.
-- =========================================================

SELECT
    CASE
        WHEN `Tenure Months` <= 12 THEN '0-12 Months'
        WHEN `Tenure Months` <= 24 THEN '13-24 Months'
        WHEN `Tenure Months` <= 48 THEN '25-48 Months'
        WHEN `Tenure Months` <= 60 THEN '49-60 Months'
        ELSE '61-72 Months'
    END AS tenure_group,
    COUNT(*) AS total_customers,
    SUM(`Churn Value`) AS churned_customers,
    ROUND(
        SUM(`Churn Value`) * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM customer_churn_data
GROUP BY tenure_group
ORDER BY MIN(`Tenure Months`);


-- =========================================================
-- 4. CHURN BY PAYMENT METHOD
-- Business question:
-- Does churn vary across the payment methods used by customers?
-- =========================================================

SELECT
    `Payment Method`,
    COUNT(*) AS total_customers,
    SUM(`Churn Value`) AS churned_customers,
    ROUND(
        SUM(`Churn Value`) * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM customer_churn_data
GROUP BY `Payment Method`
ORDER BY churn_rate DESC;


-- =========================================================
-- 5. CHURN BY INTERNET SERVICE
-- Business question:
-- How does churn differ between internet-service categories,
-- and what is the average monthly charge in each category?
-- "No" internet service is a valid customer segment, not
-- a missing value. These customers may still have phone service.
-- =========================================================

SELECT
    `Internet Service`,
    COUNT(*) AS total_customers,
    SUM(`Churn Value`) AS churned_customers,
    ROUND(
        SUM(`Churn Value`) * 100.0 / COUNT(*),
        2
    ) AS churn_rate,
    ROUND(AVG(`Monthly Charges`), 2) AS avg_monthly_charges
FROM customer_churn_data
GROUP BY `Internet Service`
ORDER BY churn_rate DESC;


-- =========================================================
-- 6. CHURN BY ONLINE SECURITY AND TECH SUPPORT
-- Business question:
-- Are customers without Online Security and/or Tech Support
-- more likely to churn?
-- =========================================================

SELECT
    `Online Security`,
    `Tech Support`,
    COUNT(*) AS total_customers,
    SUM(`Churn Value`) AS churned_customers,
    ROUND(
        SUM(`Churn Value`) * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM customer_churn_data
GROUP BY
    `Online Security`,
    `Tech Support`
ORDER BY churn_rate DESC;


-- =========================================================
-- 7. CHURNED MONTHLY REVENUE BY CONTRACT TYPE
-- Business question:
-- Which contract types account for the largest share of
-- monthly charges associated with customers who churned?
--
-- Note:
-- This measures churned monthly recurring charges (MRR),
-- not lifetime revenue lost or a forecast of future losses.
-- =========================================================

WITH churn_revenue AS (
    SELECT
        `Contract`,
        COUNT(*) AS churned_customers,
        SUM(`Monthly Charges`) AS churned_monthly_charges
    FROM customer_churn_data
    WHERE `Churn Value` = 1
    GROUP BY `Contract`
)

SELECT
    `Contract`,
    churned_customers,
    ROUND(churned_monthly_charges, 2) AS churned_monthly_charges,
    ROUND(
        churned_monthly_charges * 100.0
        / SUM(churned_monthly_charges) OVER (),
        2
    ) AS contribution_percentage
FROM churn_revenue
ORDER BY churned_monthly_charges DESC;


-- =========================================================
-- END OF SQL BUSINESS ANALYSIS
-- =========================================================
