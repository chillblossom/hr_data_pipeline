def clean_heartrate_data(data: list) -> tuple:
    """
    Clean raw heart-rate data by removing malformed or impossible values.
    """
    valid = []      # heart rate numbers that passed the check
    invalid = []    # entries that were not numbers
    for entry in data:
        if entry.isdigit():              # isdigit() returns True only if all characters are numbers
            valid.append(int(entry))     # store as integer, not string
        else:
            invalid.append(entry)        # store data that got thrown out
    return valid, invalid                # send both lists back
