# Weather Alert System – System Design

## Objective
Design a backend-oriented Weather Alert System that allows users to receive
weather-related alerts based on their city.

This project is a prototype focusing on backend flow, database design, and
scalability considerations. It is not production-level code.

---

## Part 1: Database / Schema Design

### Users Table
Stores basic user information.

Fields:
- id (Primary Key)
- name
- city (Text)

Note:
For simplicity, the prototype stores city as text. In a scalable production
design, city data would be normalized into a separate Cities table.

---

### Cities Table (Design-Level)
This table is not implemented in the prototype but is part of the system design.

Fields:
- id (Primary Key)
- name
- country

Purpose:
- Avoid city duplication
- Support user subscriptions to multiple cities
- Improve scalability

---

### Weather Data Table
Stores minimal weather information fetched from a third-party API.

Fields:
- id (Primary Key)
- city
- temperature
- condition
- timestamp

---

### Alerts Table
Stores weather alerts generated based on predefined rules.

Fields:
- id (Primary Key)
- city
- alert_type
- severity
- created_at

Note:
In a production system, alerts would reference city_id and user_id using
foreign keys.

---

## Part 2: System Design & Flow

### End-to-End Flow
1. User registers with name and city.
2. Backend periodically fetches weather data from a third-party Weather API.
3. Weather data is cached and stored to avoid repeated API calls.
4. Alert rules are evaluated (e.g., Temperature > 40°C → Heatwave).
5. Alerts are generated and stored.
6. Users can view alerts for their city.

---

### Backend → Weather API Interaction
- The backend uses a scheduled job to fetch weather data.
- Weather data is cached for a short duration to reduce API calls.

---

### Caching Strategy
- Weather API responses are cached in memory.
- Cached data is reused if it is recent (e.g., within 10 minutes).
- This reduces API cost and improves performance.

---

### Duplicate Alert Prevention (Design-Level)
- The system checks the most recent alert for the same city and alert type.
  If a similar alert was generated within a defined time window, a new alert
  is not created.

---

## Scalability Considerations
- Cities table for normalized location management
- User–City subscription mapping
- Database indexing on city and timestamp
- External cache (Redis) in production

---

## Conclusion
This project demonstrates backend system design, database planning, API
integration, and alert logic using a simplified prototype implementation.
