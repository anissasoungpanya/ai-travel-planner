POST /trips
- creates new trip item
Status Codes
201 - when created
// 201 instead of 20 because created new resource, 200 just means OK reqeust worked
200 with questions - "needs_info" status, i.e. missing required fields

GET /trips
- returns view of created trips
Status Codes
200 - list of trips
200 - empty list (i.e no trips yet created)

GET /trips/{trip_id}
- returns specfiic trip user is looking for
Status Codes
200 - return correct trip
404 - missing trip, does not exist/deleted

PATCH /trips/{trip_id}
- edits fields for specific trip (i.e. trip length changes, etc.)

DELETE /trips/{trip_id}
- deletes trip user no longer wants/needs
204 - deletes trip and returns no content of trip

