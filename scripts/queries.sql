-- ============================================================================
-- GLOBAL ENERGY DATA ANALYSIS - SQL QUERIES
-- ============================================================================
-- This file contains SQL queries for analyzing the global energy dataset.
-- Database: energy.db
-- Table: energy_data
--
-- Author: Your Name
-- Date: 2025
-- ============================================================================


-- ============================================================================
-- QUERY 1: Top 10 Countries with Highest Renewable Electricity Share (Latest Year)
-- ============================================================================
-- Purpose: Identify countries leading in renewable energy adoption
-- Metric: renewable_electricity_share (percentage)
-- Filter: Latest available year with valid data
-- ============================================================================

SELECT 
    country,
    year,
    ROUND(renewable_electricity_share, 2) as renewable_share_percent,
    ROUND(electricity_generation, 2) as total_electricity_twh,
    ROUND(renewables_electricity, 2) as renewable_electricity_twh,
    population
FROM energy_data
WHERE year = (SELECT MAX(year) FROM energy_data)
    AND renewable_electricity_share IS NOT NULL
    AND renewable_electricity_share > 0
    AND country NOT LIKE '%World%'  -- Exclude world aggregates
ORDER BY renewable_electricity_share DESC
LIMIT 10;


-- ============================================================================
-- QUERY 2: Global Primary Energy Consumption Trend by Year
-- ============================================================================
-- Purpose: Analyze how global energy consumption has changed over time
-- Metric: primary_energy_consumption (TWh)
-- Aggregation: Sum across all countries per year
-- ============================================================================

SELECT 
    year,
    ROUND(SUM(primary_energy_consumption), 2) as total_global_energy_twh,
    ROUND(AVG(primary_energy_consumption), 2) as avg_country_energy_twh,
    COUNT(DISTINCT country) as num_countries,
    ROUND(SUM(population), 0) as total_population
FROM energy_data
WHERE primary_energy_consumption IS NOT NULL
    AND primary_energy_consumption > 0
    AND country NOT LIKE '%World%'
GROUP BY year
ORDER BY year;


-- ============================================================================
-- QUERY 3: Correlation Analysis - CO₂ Emissions vs Renewable Share
-- ============================================================================
-- Purpose: Examine the relationship between renewable energy adoption 
--          and carbon emissions
-- Metrics: co2_emissions (million tonnes), renewable_electricity_share (%)
-- Filter: Countries with significant data (population > 1 million)
-- ============================================================================

SELECT 
    country,
    year,
    ROUND(co2_emissions, 2) as co2_million_tonnes,
    ROUND(renewable_electricity_share, 2) as renewable_share_percent,
    ROUND(co2_per_capita, 2) as co2_per_capita_tonnes,
    ROUND(primary_energy_consumption, 2) as energy_consumption_twh,
    population
FROM energy_data
WHERE year >= 2000
    AND co2_emissions IS NOT NULL
    AND renewable_electricity_share IS NOT NULL
    AND co2_emissions > 0
    AND population > 1000000  -- Countries with population > 1 million
    AND country NOT LIKE '%World%'
ORDER BY year DESC, co2_emissions DESC;


-- ============================================================================
-- BONUS QUERY 4: Top 10 Countries by Total CO₂ Emissions (Latest Year)
-- ============================================================================
-- Purpose: Identify the largest carbon emitters
-- ============================================================================

SELECT 
    country,
    year,
    ROUND(co2_emissions, 2) as co2_million_tonnes,
    ROUND(co2_per_capita, 2) as co2_per_capita_tonnes,
    ROUND(renewable_electricity_share, 2) as renewable_share_percent,
    ROUND(fossil_electricity / electricity_generation * 100, 2) as fossil_share_percent,
    population
FROM energy_data
WHERE year = (SELECT MAX(year) FROM energy_data)
    AND co2_emissions IS NOT NULL
    AND co2_emissions > 0
    AND country NOT LIKE '%World%'
ORDER BY co2_emissions DESC
LIMIT 10;


-- ============================================================================
-- BONUS QUERY 5: Renewable vs Fossil Fuel Electricity Generation Comparison
-- ============================================================================
-- Purpose: Compare renewable and fossil fuel electricity generation
-- ============================================================================

SELECT 
    year,
    ROUND(SUM(renewables_electricity), 2) as total_renewable_twh,
    ROUND(SUM(fossil_electricity), 2) as total_fossil_twh,
    ROUND(SUM(nuclear_electricity), 2) as total_nuclear_twh,
    ROUND(SUM(renewables_electricity) / SUM(electricity_generation) * 100, 2) as global_renewable_percent,
    ROUND(SUM(fossil_electricity) / SUM(electricity_generation) * 100, 2) as global_fossil_percent
FROM energy_data
WHERE year >= 1990
    AND renewables_electricity IS NOT NULL
    AND fossil_electricity IS NOT NULL
    AND country NOT LIKE '%World%'
GROUP BY year
ORDER BY year;


-- ============================================================================
-- BONUS QUERY 6: Energy Transition Progress - Countries Improving Renewable Share
-- ============================================================================
-- Purpose: Identify countries that have significantly increased renewable share
-- ============================================================================

WITH renewable_change AS (
    SELECT 
        country,
        MAX(CASE WHEN year = 2000 THEN renewable_electricity_share END) as renewable_2000,
        MAX(CASE WHEN year = (SELECT MAX(year) FROM energy_data) 
            THEN renewable_electricity_share END) as renewable_latest,
        MAX(year) as latest_year
    FROM energy_data
    WHERE year IN (2000, (SELECT MAX(year) FROM energy_data))
    GROUP BY country
    HAVING renewable_2000 IS NOT NULL 
        AND renewable_latest IS NOT NULL
)
SELECT 
    country,
    ROUND(renewable_2000, 2) as renewable_share_2000,
    ROUND(renewable_latest, 2) as renewable_share_latest,
    ROUND(renewable_latest - renewable_2000, 2) as improvement,
    latest_year
FROM renewable_change
WHERE (renewable_latest - renewable_2000) > 0
ORDER BY improvement DESC
LIMIT 15;
