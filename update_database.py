import sqlite3

# Connect to your existing SQLite database.
connection = sqlite3.connect("event_management.db")


# Add the role column to the users table.
connection.execute("""
    ALTER TABLE users
    ADD COLUMN role VARCHAR(20) NOT NULL DEFAULT 'user'
""")

# Add the user_id column to the attendees table.
connection.execute("""
    ALTER TABLE attendees
    ADD COLUMN user_id INTEGER NOT NULL
    REFERENCES users(id)
""")
# Save the database changes.
connection.commit()

# Close the database connection.
connection.close()

#print("User role column added successfully!")

print("Attendee user_id column added successfully!")