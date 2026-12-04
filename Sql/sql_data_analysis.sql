-- ==========================================
-- BIKE SHARING PROJECT
-- SQL DATA ANALYSES
-- Ravenclaw Team 2026
-- ==========================================

USE bike_sharing;

-- Dataset covers daily and hourly bike-sharing records
-- from 2011 to 2012.

-- ==========================================
-- 1. HOURLY DEMAND ANALYSIS
-- ==========================================
-- Calculate average rentals for each hour
SELECT hr,
ROUND(AVG(cnt), 2) AS average_rentals,
ROUND(AVG(casual), 2) AS average_casual_rentals,
ROUND(AVG(registered), 2) AS average_registered_rentals
FROM hour
GROUP BY hr
ORDER BY hr;

-- Key Findings:
-- Demand peaks at 08:00 in the morning and 17:00 in the evening.
-- Registered users account for most rentals during these peak hours.
-- Casual users show stronger demand during the middle of the day.
-- These patterns may indicate commuting behaviour among registered users.

-- ==========================================
-- 2. CUSTOMER BEHAVIOUR ANALYSIS
-- ==========================================
-- Compare casual and registered users
SELECT 
SUM(casual) AS total_casual_rentals,
SUM(registered) AS total_registered_rentals,
ROUND(AVG(casual), 2) AS average_daily_casual_rentals,
ROUND(AVG(registered), 2) AS average_daily_registered_rentals
FROM day;

-- Key Findings:
-- Registered users generated more rentals than casual users.
-- Registered users averaged 3,656.17 rentals per day.
-- Casual users averaged 848.18 rentals per day.
-- Registered users generated approximately 4.3 times more rentals
-- than casual users during the study period.

-- Compare casual and registered rentals by hour
SELECT hr,
ROUND(AVG(casual), 2) AS average_casual_rentals,
ROUND(AVG(registered), 2) AS average_registered_rentals
FROM hour
GROUP BY hr
ORDER BY hr;

-- Key Findings:
-- Registered users show strong morning and evening demand peaks.
-- Their highest average rental demand occurs at 17:00.
-- Casual users show stronger demand during daytime hours.
-- Their highest average rental demand occurs at 14:00.
-- These patterns suggest different usage behaviours between
-- registered and casual users.

-- ==========================================
-- 3. WORKING DAY VS NON-WORKING DAY ANALYSIS
-- ==========================================
-- Compare bike rentals on working and non-working days
SELECT workingday,
ROUND(AVG(cnt), 2) AS average_rentals,
ROUND(AVG(casual), 2) AS average_casual_rentals,
ROUND(AVG(registered), 2) AS average_registered_rentals
FROM day
GROUP BY workingday
ORDER BY workingday;

-- Key Findings:
-- Average total rentals are slightly higher on working days.
-- Casual users generate more rentals on non-working days.
-- Registered users generate more rentals on working days.
-- These results suggest different usage patterns between
-- registered and casual users.

-- Calculate average rentals for each day of the week
SELECT weekday,
ROUND(AVG(cnt), 2) AS average_rentals,
ROUND(AVG(casual), 2) AS average_casual_rentals,
ROUND(AVG(registered), 2) AS average_registered_rentals
FROM day
GROUP BY weekday
ORDER BY weekday;

-- Key Findings:
-- Friday has the highest average total rentals.
-- Saturday has the highest average casual rentals.
-- Thursday has the highest average registered rentals.
-- Registered users show stronger demand during weekdays.
-- Casual users show stronger demand during weekends.

-- ==========================================
-- 4. SEASONAL AND MONTHLY ANALYSIS
-- ==========================================
-- Calculate average rentals for each season
SELECT season.digit, season.season,
ROUND(AVG(day.cnt), 2) AS average_rentals,
ROUND(AVG(day.casual), 2) AS average_casual_rentals,
ROUND(AVG(day.registered), 2) AS average_registered_rentals
FROM day
JOIN season
ON day.season = season.digit
GROUP BY season.digit, season.season
ORDER BY season.digit;

-- Key Findings:
-- Fall has the highest average daily bike rentals.
-- Spring has the lowest average daily bike rentals.
-- Both casual and registered users show their highest
-- average demand during fall.
-- Registered users maintain relatively strong demand during winter.
-- Casual user demand varies more noticeably across seasons.

-- Calculate average rentals for each month
SELECT mnth,
ROUND(AVG(cnt), 2) AS average_rentals,
ROUND(AVG(casual), 2) AS average_casual_rentals,
ROUND(AVG(registered), 2) AS average_registered_rentals
FROM day
GROUP BY mnth
ORDER BY mnth;

-- Key Findings:
-- June has the highest average total rentals.
-- January has the lowest average total rentals.
-- Casual users have their highest average demand in July.
-- Registered users have their highest average demand in September.
-- Bike-sharing demand is generally stronger between May and September.
-- Demand decreases towards the end of the year.

-- ==========================================
-- 5. WEATHER IMPACT ANALYSIS
-- ==========================================
-- Calculate average rentals for each weather condition
SELECT weathersit.digit, weathersit.weather,
ROUND(AVG(day.cnt), 2) AS average_rentals,
ROUND(AVG(day.casual), 2) AS average_casual_rentals,
ROUND(AVG(day.registered), 2) AS average_registered_rentals
FROM day
JOIN weathersit
ON day.weathersit = weathersit.digit
GROUP BY weathersit.digit, weathersit.weather
ORDER BY weathersit.digit;

-- Key Findings:
-- Clear weather conditions have the highest average daily rentals.
-- Mist and cloudy conditions are associated with lower demand.
-- Light rain and snow have the lowest average daily rentals.
-- Both casual and registered users reduce their rentals
-- under worse weather conditions.
-- Average total rentals are approximately 63% lower
-- during light rain and snow than during clear weather.

-- Compare rental percentage decrease between clear weather and light rain or snow
-- The following calculations use the average rental values obtained from the weather analysis above.
SELECT ROUND(((964.03 - 185.48) / 964.03) * 100, 2) AS casual_percentage_decrease,
ROUND(((3912.76 - 1617.81) / 3912.76) * 100, 2) AS registered_percentage_decrease;

-- Key Findings:
-- Casual rentals decrease by 80.76% during light rain and snow.
-- Registered rentals decrease by 58.65%.
-- Casual users show a larger percentage decrease in demand.
-- Casual users appear more sensitive to unfavourable weather.
-- Registered users maintain relatively stronger demand.

-- ==========================================
-- 6. DEMAND ANOMALY INVESTIGATION
-- ==========================================
-- Identify the 10 days with the highest rental demand
SELECT dteday, cnt, casual, registered, season, weathersit
FROM day
ORDER BY cnt DESC
LIMIT 10;

-- Key Findings:
-- September 2012 appears frequently among the ten highest-demand days.
-- Most of the ten highest-demand days occurred under clear weather.
-- Registered users contributed substantially to high daily demand.
-- Casual users also generated high rental volumes on certain days.
-- These high-demand days require further investigation
-- before being classified as anomalies.

-- Identify the 10 days with the lowest rental demand
SELECT dteday, cnt, casual, registered, season, weathersit
FROM day
ORDER BY cnt ASC
LIMIT 10;

-- Check hourly records for dates with unusually low demand
SELECT dteday,
COUNT(*) AS recorded_hours,
MIN(hr) AS first_recorded_hour,
MAX(hr) AS last_recorded_hour,
SUM(cnt) AS total_hourly_rentals
FROM hour
WHERE dteday IN ('2012-10-29', '2011-01-27', '2012-10-30')
GROUP BY dteday
ORDER BY dteday;

-- Key Findings:
-- The three investigated dates have fewer than 24 recorded hours.
-- 29 October 2012 contains only 1 recorded hour.
-- 27 January 2011 contains only 8 recorded hours.
-- 30 October 2012 contains only 11 recorded hours.
-- Their daily rental totals should not be treated as
-- reliable full-day demand measurements.

-- Compare daily and hourly rental totals for incomplete dates
SELECT day.dteday, day.cnt AS daily_rentals,
SUM(hour.cnt) AS hourly_rentals,
COUNT(hour.hr) AS recorded_hours
FROM day
JOIN hour
ON day.dteday = hour.dteday
WHERE day.dteday IN ('2011-01-27', '2012-10-29', '2012-10-30')
GROUP BY day.dteday, day.cnt
ORDER BY day.dteday;

-- Key Findings:
-- Daily and hourly rental totals match for all three dates.
-- The dates have incomplete hourly coverage.
-- 29 October 2012 has only 1 recorded hour.
-- 27 January 2011 has only 8 recorded hours.
-- 30 October 2012 has only 11 recorded hours.
-- These dates should be flagged when analysing low demand.
-- Matching totals confirm consistency, but not completeness.

-- ==========================================
-- 7. BUSINESS FINDINGS AND RECOMMENDATIONS
-- ==========================================
-- BUSINESS FINDINGS

-- 1. Hourly Demand:
-- Bike rentals show clear morning and evening demand peaks.
-- Registered users contribute most to these peak periods.

-- 2. Customer Behaviour:
-- Registered users generate more rentals overall.
-- Casual users show stronger daytime demand.

-- 3. Weekday vs Weekend:
-- Registered users generate more rentals on working days.
-- Casual users generate more rentals on non-working days.

-- 4. Seasonal and Monthly Demand:
-- Fall has the highest average seasonal demand.
-- June has the highest average monthly demand.
-- January has the lowest average monthly demand.

-- 5. Weather Impact:
-- Clear weather is associated with higher rental demand.
-- Casual users show a larger percentage decrease during
-- light rain and snow than registered users.

-- 6. Demand Anomalies:
-- Some unusually low-demand dates have incomplete hourly data.
-- Daily and hourly totals match, but matching totals do not
-- guarantee complete hourly coverage.

-- BUSINESS RECOMMENDATIONS

-- 1. Maintain sufficient bike availability during
-- morning and evening peak hours.

-- 2. Focus on registered customer retention and
-- commuter service reliability.

-- 3. Develop recreational promotions for casual users
-- during weekends and favourable weather.

-- 4. Prepare operational resources for periods of
-- higher seasonal and monthly demand.

-- 5. Use weather forecasts to support bike redistribution
-- and operational planning.

-- 6. Investigate incomplete records before making
-- business decisions based on unusually low demand.
