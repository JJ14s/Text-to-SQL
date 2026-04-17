def generate_sql(question):
    # Simple prompt-based logic (replace with OpenAI later)

    if "failed jobs" in question.lower():
        return """
        SELECT * FROM jobs
        WHERE status = 'FAILED'
        AND created_at >= datetime('now', '-2 hours')
        """
    
    return "SELECT * FROM jobs"