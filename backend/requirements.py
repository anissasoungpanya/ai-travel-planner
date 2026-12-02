# Turns user's prompt into a structured request

# --- Parse user's request to structured request ---
# Input: raw user request string
# Output: structured dict obtained from user's request
def parse_request(str):
    request = {
        ...
    }

    missing = check_request(request)    

    return request

# --- Parse request created for missing fields, ask follow up questions ---
# Input: initial structured request created by parse_request
# Output: list of missing field names
def check_request(dict):
    ...

# --- Ask follow up questions for missing fields ---
# Input: list of missing field names
# dict of questions to missing field names
# Output: dict of missing field: filled value
def ask_questions(list):
    ...