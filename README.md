update the README

The README still lists this bug, so remove it in two places.

Delete this line under "Known limitations":

- Marking an enquiry that doesn't exist as resolved still reports success

Delete this line under "Roadmap", "Short term":

- Return an error when resolving an enquiry that doesn't exist

Also change the test sentence under "Running the tests" to:

There are 4 tests. They check a known question, an unknown question, that an empty enquiry is rejected, and that resolving a missing enquiry returns a 404. Tests use a temporary database, so they never touch real data.