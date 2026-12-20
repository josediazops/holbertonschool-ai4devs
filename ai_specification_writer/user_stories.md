# User Stories: Carpool Connect

### User Story 1
As a passenger, I want to search for nearby drivers going my way so that I can find an affordable ride quickly.

**Acceptance Criteria**:
- User enters pickup and destination.
- System displays available drivers within 5 km of the pickup point.
- Ride can be requested in under 2 minutes.

**Priority**: MVP

### User Story 2
As a driver, I want to post my route and available seats so that I can fill empty seats and share fuel costs.

**Acceptance Criteria**:
- Driver enters start, destination, departure time, and number of seats (1 to 6).
- The ride appears in passenger search results within 30 seconds.
- Driver can edit or cancel the ride before it starts.

**Priority**: MVP

### User Story 3
As a driver, I want to accept or decline ride requests so that I stay in control of who rides with me.

**Acceptance Criteria**:
- Driver receives a notification for each request.
- Driver can accept or decline with one tap.
- Passenger is notified of the decision within 10 seconds.

**Priority**: MVP

### User Story 4
As a passenger, I want to create an account with a verified profile so that drivers can trust me.

**Acceptance Criteria**:
- User signs up with email or phone and confirms it with a code.
- Profile includes name and photo.
- Unverified users cannot book or post rides.

**Priority**: MVP

### User Story 5
As a passenger, I want to pay my share of the fuel cost in the app so that I don't have to handle cash.

**Acceptance Criteria**:
- App shows the cost before the ride is confirmed.
- Payment is charged automatically after the ride ends.
- User receives a receipt by email or in the app.

**Priority**: High

### User Story 6
As a driver, I want to receive my cost share automatically so that I don't have to chase passengers for money.

**Acceptance Criteria**:
- Payment is transferred to the driver's account within 2 business days.
- Driver can view earnings per ride.
- Total payment cannot exceed the trip's cost share, so drivers cannot make a profit.

**Priority**: High

### User Story 7
As a passenger, I want to rate and review my driver after a ride so that other riders can choose safely.

**Acceptance Criteria**:
- Rating prompt (1 to 5 stars and optional comment) appears after the ride ends.
- Rating appears on the driver's profile within 1 minute.
- Each ride can be rated only once per user.

**Priority**: High

### User Story 8
As a passenger, I want to share my live trip with a trusted contact so that I feel safe riding with a stranger.

**Acceptance Criteria**:
- User can choose a contact before or during the ride.
- Contact receives a link showing the live location.
- Sharing stops automatically when the ride ends.

**Priority**: High

### User Story 9
As a commuter, I want to set up a recurring weekly ride so that I don't have to book every day.

**Acceptance Criteria**:
- User selects days of the week and a time.
- Rides are created automatically each week.
- User can skip or cancel a single day without deleting the schedule.

**Priority**: Medium

### User Story 10
As an employee, I want to ride only with coworkers from my company so that I feel more comfortable.

**Acceptance Criteria**:
- User can join a group using a company email address.
- User can filter search results to show group members only.
- Non-members cannot see group-only rides.

**Priority**: Medium

### User Story 11
As a user, I want to see how much fuel and CO2 I have saved so that I feel motivated to keep carpooling.

**Acceptance Criteria**:
- Dashboard shows total rides, fuel saved, and CO2 avoided.
- Numbers update within 1 minute of a completed ride.
- User can view results by week or month.

**Priority**: Low

### User Story 12
As an employer, I want to see how many employees use Carpool Connect so that I can measure the effect on parking demand.

**Acceptance Criteria**:
- Admin dashboard shows the number of active riders and rides per week.
- Data is anonymous and shows no personal trip details.
- Admin can export the report as a CSV file.

**Priority**: Low
