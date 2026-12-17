# User Stories: Carpool Connect

### User Story 1
As a new user, I want to create a verified profile so that others can trust who they are riding with.

**Acceptance Criteria**:
- User signs up with an email address and phone number and confirms both.
- Drivers cannot offer rides until their driver's license is approved.
- Verified profiles display a "Verified" badge.

**Priority**: MVP

### User Story 2
As a driver, I want to publish my commute route and schedule so that I can fill my empty seats.

**Acceptance Criteria**:
- Driver enters start point, destination, arrival time, days of the week and number of seats.
- Driver sets a maximum detour distance.
- The published commute can be edited or deleted.

**Priority**: MVP

### User Story 3
As a passenger, I want to search for drivers whose commute matches mine so that I can find a reliable ride.

**Acceptance Criteria**:
- Passenger enters pickup point, destination and desired arrival time.
- Results show only drivers with free seats whose detour limit covers the pickup and whose arrival time is within 15 minutes of the desired time.
- If there are no matches, the passenger is told so and can save the search to be notified later.

**Priority**: MVP

### User Story 4
As a passenger, I want to request a seat and get the driver's answer so that I know my ride is confirmed.

**Acceptance Criteria**:
- Driver receives a notification and can accept or decline the request.
- Passenger is notified of the driver's decision.
- Accepting a request reduces the number of free seats, and a full ride cannot be requested.

**Priority**: MVP

### User Story 5
As a passenger, I want to pay my share in the app so that I don't have to handle cash.

**Acceptance Criteria**:
- The price is shown before the passenger requests a seat.
- The passenger is charged only after the ride is completed, and receives a receipt.
- A failed payment notifies the passenger and blocks new requests until it is resolved.

**Priority**: High

### User Story 6
As a commuter, I want to book a recurring weekly ride so that I don't have to search every day.

**Acceptance Criteria**:
- Passenger selects the days of the week to repeat the ride.
- Once the driver accepts, rides are created automatically for those days.
- Either side can cancel a single day without ending the whole series.

**Priority**: High

### User Story 7
As a passenger, I want to see my driver's live location and arrival time so that I can be ready at the pickup point.

**Acceptance Criteria**:
- The driver's location is visible only to confirmed passengers, from 15 minutes before pickup until the ride ends.
- The estimated arrival time updates at least once per minute.
- Passengers are notified immediately if the driver cancels.

**Priority**: High

### User Story 8
As a rider, I want to rate the other person after a ride so that the community stays safe and respectful.

**Acceptance Criteria**:
- Drivers and passengers can give 1 to 5 stars and an optional comment after a completed ride.
- Only one rating is allowed per person per ride.
- The average rating appears on each profile.

**Priority**: Medium

### User Story 9
As a passenger, I want to be offered a backup driver if mine cancels so that I still get to work on time.

**Acceptance Criteria**:
- A cancellation automatically triggers a search for drivers on the same route and arrival time.
- The passenger can request a seat from the suggested list in one tap.
- If no backup driver is found, the passenger is told immediately.

**Priority**: Medium

### User Story 10
As a passenger, I want to share my trip with a trusted contact so that someone knows where I am.

**Acceptance Criteria**:
- Passenger sends a tracking link to a contact of their choice.
- The link shows the driver's name, vehicle and live location, and expires when the ride ends.
- Passenger can stop sharing at any time.

**Priority**: Medium

### User Story 11
As an employee or student, I want to limit matches to my organization so that I ride only with coworkers or classmates.

**Acceptance Criteria**:
- User joins an organization by verifying an email address on its domain.
- When the filter is on, only verified members of that organization appear in results.
- User can turn the filter off at any time.

**Priority**: Low

### User Story 12
As a commuter, I want to see the money and CO2 I have saved so that I stay motivated to carpool.

**Acceptance Criteria**:
- A dashboard shows estimated savings per ride and in total.
- Only completed rides are counted.
- Totals update after each completed ride.

**Priority**: Low
