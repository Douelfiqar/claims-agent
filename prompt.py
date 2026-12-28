def make_prompt(text):
    return f"""Read this line of an insurance contract:
    {text}

    Write its rule as YAML, in the same form as this example:

    pizza:
        percent: 50
        extra: 1

    Start with the name: crown, cleaning or hearing aid. Write only the YAML."""