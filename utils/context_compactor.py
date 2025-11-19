def compact_context(text):
    if len(text) > 200:
        return text[:200] + "...[compressed]"
    return text
