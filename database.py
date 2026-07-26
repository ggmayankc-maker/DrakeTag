import sqlite3

# ----------------------------------
# DATABASE CONNECTION
# ----------------------------------

conn = sqlite3.connect(
    "members.db",
    check_same_thread=False
)

cursor = conn.cursor()


# ----------------------------------
# CREATE TABLE
# ----------------------------------

cursor.execute("""

CREATE TABLE IF NOT EXISTS members(

    chat_id INTEGER,

    user_id INTEGER,

    name TEXT,

    PRIMARY KEY(chat_id,user_id)

)

""")


conn.commit()


# ----------------------------------
# SAVE MEMBER
# ----------------------------------

def save_member(chat_id,user_id,name):

    cursor.execute(

        """
        INSERT OR REPLACE INTO
        members
        VALUES(?,?,?)
        """,

        (chat_id,user_id,name)

    )

    conn.commit()



# ----------------------------------
# GET ALL MEMBERS
# ----------------------------------

def get_members(chat_id):

    cursor.execute(

        """
        SELECT user_id,name
        FROM members
        WHERE chat_id=?
        """,

        (chat_id,)

    )

    return cursor.fetchall()



# ----------------------------------
# TOTAL MEMBERS
# ----------------------------------

def total_members(chat_id):

    cursor.execute(

        """
        SELECT COUNT(*)
        FROM members
        WHERE chat_id=?
        """,

        (chat_id,)

    )

    return cursor.fetchone()[0]



# ----------------------------------
# CHECK MEMBER EXISTS
# ----------------------------------

def member_exists(chat_id,user_id):

    cursor.execute(

        """
        SELECT *
        FROM members
        WHERE chat_id=?
        AND user_id=?
        """,

        (chat_id,user_id)

    )

    data = cursor.fetchone()

    return data is not None



# ----------------------------------
# REMOVE MEMBER
# ----------------------------------

def remove_member(chat_id,user_id):

    cursor.execute(

        """
        DELETE FROM members
        WHERE chat_id=?
        AND user_id=?
        """,

        (chat_id,user_id)

    )

    conn.commit()



# ----------------------------------
# DELETE ALL MEMBERS
# ----------------------------------

def clear_group(chat_id):

    cursor.execute(

        """
        DELETE FROM members
        WHERE chat_id=?
        """,

        (chat_id,)

    )

    conn.commit()



# ----------------------------------
# CLOSE DATABASE
# ----------------------------------

def close_database():

    conn.close()