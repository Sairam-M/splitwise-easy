"""Your SQL practice for step 11. Replace each None with one SQL command, as a string.

Mona runs each command, in this order, on a brand-new empty database (not practice.db).
Skipping step 11? Leave this file as it is.
"""

# Make a table called groups, with two columns:
#   id: a whole number that counts up by itself (INTEGER PRIMARY KEY)
#   name: text, which can't be left empty (TEXT NOT NULL)
CREATE_GROUPS = "CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL)"

# Add one group. Its name comes in through a ? placeholder.
ADD_GROUP = "INSERT INTO groups (name) VALUES (?)"

# Read the id and name of one group, picked by its id, through a ?.
GROUP_BY_ID = "SELECT id, name FROM groups WHERE id = ?"

# Give one group a new name. The new name comes first, then the id, each through a ?.
RENAME_GROUP = "UPDATE groups SET name = ? WHERE id = ?"

# Add a column called note, of type TEXT, to the groups table.
ADD_NOTE_COLUMN = "ALTER TABLE groups ADD COLUMN note TEXT"
