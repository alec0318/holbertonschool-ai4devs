# API Requirements — Ride Sharing API

## Domain
Peer-to-peer ride sharing: drivers publish rides, passengers search for and book seats.

## Target Users
- Passengers: find rides, book seats, cancel bookings
- Drivers: publish rides, manage seats, accept or reject bookings
- Mobile/web developers: integrate the API into client apps
- Admins: moderate users and rides

## Core Operations
1. Register user (`POST /users`)
2. Log in and obtain token (`POST /auth/login`)
3. Get user profile (`GET /users/{id}`)
4. Create ride (`POST /rides`)
5. Search rides by origin, destination and date (`GET /rides`)
6. Get ride details by ID (`GET /rides/{id}`)
7. Update ride (`PATCH /rides/{id}`)
8. Cancel ride (`DELETE /rides/{id}`)
9. Book seats on a ride (`POST /rides/{id}/bookings`)
10. List my bookings (`GET /users/{id}/bookings`)
11. Cancel booking (`DELETE /bookings/{id}`)
12. Rate driver or passenger after a ride (`POST /rides/{id}/ratings`)

## Data Rules
- Email must be valid and unique per user
- Password must be at least 8 characters, with a letter and a digit
- Origin and destination are required and must differ
- Departure time must be in the future
- Seats offered must be an integer from 1 to 8
- Price per seat must be >= 0 and have at most 2 decimals
- Seats booked must be >= 1 and <= seats still available (no overbooking)
- A user cannot book their own ride or book the same ride twice
- Rating must be an integer from 1 to 5, only by participants of a completed ride
- Only the ride owner can update or cancel a ride; only the booker can cancel a booking
- Rides with confirmed bookings cannot be deleted, only cancelled

## Non-Functional
- Response time: p95 < 200ms for reads, < 500ms for writes
- Authentication: JWT bearer tokens required on all endpoints except register and login; tokens expire after 1 hour
- Authorization: role-based (passenger, driver, admin)
- Rate limits: 100 requests/min per user, 10 requests/min per IP on login; return `429` with `Retry-After`
- Availability: 99.5% uptime
- Transport: HTTPS only; passwords hashed (bcrypt or argon2)
- Errors: consistent JSON body `{ "error": { "code", "message" } }` with correct HTTP status codes
- Pagination: list endpoints support `limit` and `offset` (max 50 per page)
