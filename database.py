
import os
import sqlite3
import json


# Use the environment variable if provided.
# Otherwise, use jobs.db in the current project folder.
DATABASE_NAME = os.getenv("DATABASE_PATH", "jobs.db")


def get_connection():

    # Create the database directory if it does not exist.
    database_directory = os.path.dirname(DATABASE_NAME)

    if database_directory:
        os.makedirs(database_directory, exist_ok=True)

    connection = sqlite3.connect(DATABASE_NAME)

    return connection


def create_jobs_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            required_skills TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()

    print("Jobs table created successfully!")


def insert_jobs():

    from tool_calling import jobs

    connection = get_connection()
    cursor = connection.cursor()

    for job in jobs:

        cursor.execute("""
            INSERT OR REPLACE INTO jobs
            (id, title, company, required_skills)
            VALUES (?, ?, ?, ?)
        """, (
            job["id"],
            job["title"],
            job["company"],
            json.dumps(job["required_skills"])
        ))

    connection.commit()

    connection.close()

    print("All existing jobs inserted successfully!")


def get_all_jobs():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, company, required_skills
        FROM jobs
    """)

    rows = cursor.fetchall()

    connection.close()

    jobs_list = []

    for row in rows:

        job = {
            "id": row[0],
            "title": row[1],
            "company": row[2],
            "required_skills": json.loads(row[3])
        }

        jobs_list.append(job)

    return jobs_list


if __name__ == "__main__":

    create_jobs_table()
    insert_jobs()

    print("\nRetrieving jobs from SQLite...\n")

    stored_jobs = get_all_jobs()

    for job in stored_jobs:

        print("ID:", job["id"])
        print("Title:", job["title"])
        print("Company:", job["company"])
        print("Required Skills:", job["required_skills"])
        print("--------------------------------")
