def date_convertor(date_str):
    # Converts a date string in the format 'YYYY-MM-DD' to 'DD/MM/YYYY'.
    year, month, day = date_str.split('-')
    return f"{day}/{month}/{year}"