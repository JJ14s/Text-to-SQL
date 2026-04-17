def explain_query(sql):
    return f"""
This query retrieves data from the jobs table.

It filters:
- Failed jobs
- Within a recent time window

SQL:
{sql}
"""